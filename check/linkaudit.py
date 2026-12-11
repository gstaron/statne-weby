#!/usr/bin/env python3
"""Kontrola nefunkčných odkazov na viacerých štátnych weboch naraz.

Vychádza z mvcr-check/audit.py (kontrola mv.gov.cz), rozšírené o:
  * viac webov v jednom behu (každý web vo vlastnom vlákne),
  * GLOBÁLNY limiter na hostiteľa: najviac 1 požiadavka za GAP s (predvolene 2 s) na jeden server,
    spoločný pre crawl, kontrolu interných aj externých odkazov a pre všetky weby,
  * spoločnú cache externých URL: každá cudzia URL sa overí raz, aj keď na ňu odkazuje viac webov,
  * backoff pri 429 / 503 s Retry-After / sérii 403; po opakovanom bloku sa hostiteľ označí „blocked“
    a ďalšie požiadavky naň sa už neposielajú (v reporte kategória blocked, nie chyba odkazu),
  * robots.txt (vrátane Crawl-delay) pri prechádzaní webu, strop MAX_PAGES HTML stránok na web.

Použitie:
    python3 -I check/linkaudit.py run check/pilot.txt pilot     # všetky fázy, dá sa prerušiť a spustiť znova
    python3 -I check/linkaudit.py report check/pilot.txt pilot  # len reporty z existujúcich dát

Súbor webov: riadok „slug URL“ (URL = adresa zo SOVM; presmerovanie sa dohľadá).
Posielajú sa len požiadavky GET/HEAD s User-Agentom UA.
"""
import csv
import json
import os
import re
import subprocess
import sys
import threading
import time
import traceback
from collections import Counter, defaultdict, deque
from concurrent.futures import ThreadPoolExecutor
from urllib import robotparser
from urllib.parse import quote, unquote, urljoin, urlsplit, urlunsplit, parse_qsl

import requests
from bs4 import BeautifulSoup

# Kontakt do User-Agenta (e-mail alebo URL) sa zadáva cez LINKCHECK_CONTACT; bez neho sa ostrý beh nespustí.
CONTACT = os.environ.get("LINKCHECK_CONTACT", "").strip()
UA = f"statne-weby-linkcheck/1.1 (+{CONTACT})" if CONTACT else "statne-weby-linkcheck/1.1"
SITE_PARALLEL = int(os.environ.get("SITE_PARALLEL", "40"))  # koľko webov sa prechádza naraz
GAP = float(os.environ.get("GAP", "2.0"))
MAX_PAGES = int(os.environ.get("MAX_PAGES", "1000"))
EXT_THREADS = int(os.environ.get("EXT_THREADS", "6"))     # vlákna na externé hostiteľa v rámci jedného webu
FILE_RE = re.compile(r"\.(pdf|docx?|xlsx?|pptx?|odt|ods|odp|zip|rar|7z|jpe?g|png|gif|webp|svg|ico|mp4|mp3|css|js|xml|txt|csv|rtf|json|woff2?|ttf)$", re.I)
TRAP_PARAMS = re.compile(r"^(date|datum|day|den|month|mesic|year|rok|from|to|od|do|start|end|week|calendar|kalendar|"
                         r"filter.*|sort.*|order.*|q|query|search|hledat|s|keyword|tag|print|tisk|lang|format)$", re.I)
MAX_QUERY_VARIANTS = 10
MAX_PAGE_NUM = 200
SOCIAL = ("facebook.com", "youtube.com", "youtu.be", "instagram.com", "x.com", "twitter.com", "linkedin.com",
          "google.com", "goo.gl", "tiktok.com", "threads.net")
# Odkazy „zdieľať na…“ obsahujú adresu stránky, takže sú unikátne pre každú stránku a ich overovanie
# by len zaťažovalo sociálne siete (v pilote tisíce požiadaviek na facebook.com/x.com). Neoverujú sa.
SHARE_RE = re.compile(r"^https?://([a-z0-9-]+\.)*(facebook\.com/(sharer|share|dialog/(share|feed))|"
                      r"(twitter|x)\.com/(intent/|share)|linkedin\.com/(shareArticle|sharing/|cws/share)|"
                      r"pinterest\.[a-z.]+/pin/create|reddit\.com/submit|t\.me/share|telegram\.me/share|"
                      r"(api\.)?whatsapp\.com/send|wa\.me/\?|mail\.google\.com/mail/.*[?&]view=cm|"
                      r"addtoany\.com/(add_to|share)|tumblr\.com/(share|widgets/share)|vk\.com/share|"
                      r"plus\.google\.com/share|bsky\.app/intent/|threads\.net/intent/)", re.I)

LOG_LOCK = threading.Lock()


def log(site, *a):
    with LOG_LOCK:
        print(time.strftime("%H:%M:%S"), f"[{site}]", *a, flush=True)


# ---------------------------------------------------------------- globálny limiter na hostiteľa
class HostBlocked(Exception):
    pass


class Gate:
    def __init__(self, host):
        self.host, self.lock = host, threading.Lock()
        self.next, self.gap = 0.0, GAP
        self.count, self.c429, self.c403, self.blocked = 0, 0, 0, False
        self.events = []

    def wait(self):
        with self.lock:
            if self.blocked:
                raise HostBlocked(self.host)
            now = time.time()
            t = max(now, self.next)
            self.next = t + self.gap
            self.count += 1
        if t > now:
            time.sleep(t - now)

    def note(self, status, retry_after=None):
        with self.lock:
            now = time.time()
            if status == 429 or (status == 503 and retry_after):
                self.c429 += 1
                try:
                    ra = min(int(retry_after), 1800)
                except (TypeError, ValueError):
                    ra = 0
                pause = max(ra, (60, 300, 900)[min(self.c429 - 1, 2)])
                self.next = max(self.next, now + pause)
                self.events.append({"t": now, "status": status, "pause_s": pause})
                if self.c429 >= 3:
                    self.blocked = True
                    self.events.append({"t": now, "blocked": True})
            elif status == 403:
                self.c403 += 1
                if self.c403 in (5, 10):  # séria 403 = pravdepodobne WAF, nie zakázaná stránka
                    self.next = max(self.next, now + 300)
                    self.events.append({"t": now, "status": 403, "series": self.c403, "pause_s": 300})
                if self.c403 >= 15:
                    self.blocked = True
                    self.events.append({"t": now, "blocked": True})
            elif status is not None and status < 400:
                self.c429 = self.c403 = 0

    def set_gap(self, gap):
        with self.lock:
            self.gap = max(self.gap, gap)


GATES, GATES_LOCK = {}, threading.Lock()


def gate(host):
    with GATES_LOCK:
        g = GATES.get(host)
        if g is None:
            g = GATES[host] = Gate(host)
        return g


_tl = threading.local()


def session():
    s = getattr(_tl, "s", None)
    if s is None:
        s = _tl.s = requests.Session()
        s.headers.update({"User-Agent": UA, "Accept": "text/html,application/xhtml+xml,*/*;q=0.8",
                          "Accept-Language": "cs,en;q=0.8"})
    return s


# Kontrolované weby s neúplným reťazcom certifikátov (prehliadače ho doplnia cez AIA, Python nie):
# prechádzajú sa bez overenia certifikátu a chyba sa uvedie v reporte webu.
INSECURE_HOSTS = set()


def request(method, url):
    h = urlsplit(url).hostname or ""
    g = gate(h)
    g.wait()
    r = session().request(method, url, timeout=(10, 25), allow_redirects=False, stream=True,
                          verify=h not in INSECURE_HOSTS)
    g.note(r.status_code, r.headers.get("Retry-After"))
    return r


def classify_error(e):
    m = str(e)
    if isinstance(e, HostBlocked):
        return "blocked"
    if isinstance(e, (requests.exceptions.InvalidURL, requests.exceptions.MissingSchema,
                      requests.exceptions.InvalidSchema, ValueError, UnicodeError)):
        return "malformed"
    if isinstance(e, requests.exceptions.SSLError) or "SSL" in m or "certificate" in m:
        return "tls"
    if any(x in m for x in ("NameResolution", "Name or service not known", "No address associated",
                            "getaddrinfo", "Temporary failure in name resolution")):
        return "dns"
    if isinstance(e, requests.exceptions.Timeout) or "timed out" in m:
        return "timeout"
    if "Connection refused" in m:
        return "refused"
    return "connection"


def check(url, method_first="HEAD", body_hosts=()):
    """Ručne sleduje presmerovania. Vracia {chain, status, final, error, error_type, ctype, server[, body]}."""
    chain, cur, seen = [], url, set()
    for _ in range(12):
        if cur in seen:
            return {"chain": chain, "status": None, "final": cur, "error": "redirect loop", "error_type": "redirect_loop"}
        seen.add(cur)
        try:
            r = request(method_first, cur)
            method = method_first
            if method == "HEAD" and (r.status_code >= 400 or r.status_code == 300) and r.status_code != 429:
                r.close()
                r = request("GET", cur)
                method = "GET"
            code, loc, ctype = r.status_code, r.headers.get("Location"), r.headers.get("Content-Type", "")
            server, body = r.headers.get("Server", ""), None
            if code == 200 and "html" in ctype and (urlsplit(cur).hostname or "") in body_hosts:
                r.encoding = r.encoding if r.encoding and r.encoding.lower() != "iso-8859-1" else "utf-8"
                body = r.text
            r.close()
        except Exception as e:
            chain.append({"url": cur, "status": None, "error": f"{type(e).__name__}: {str(e)[:250]}"})
            return {"chain": chain, "status": None, "final": cur, "error": chain[-1]["error"], "error_type": classify_error(e)}
        chain.append({"url": cur, "status": code, "method": method})
        if code in (301, 302, 303, 307, 308) and loc:
            try:
                cur = urljoin(cur, loc.strip())
            except ValueError:
                return {"chain": chain, "status": code, "final": loc, "error": "bad Location", "error_type": "malformed"}
            continue
        res = {"chain": chain, "status": code, "final": cur, "ctype": ctype, "server": server}
        if body is not None:
            res["body"] = body
        return res
    return {"chain": chain, "status": None, "final": cur, "error": "too many redirects", "error_type": "redirect_loop"}


# ---------------------------------------------------------------- pomocné
def normalize(base, raw):
    raw = (raw or "").strip()
    if not raw or raw.startswith(("#", "javascript:", "mailto:", "tel:", "data:", "sms:", "callto:", "skype:")):
        return None
    try:
        u = urljoin(base, raw)
        p = urlsplit(u)
    except ValueError:
        return "MALFORMED:" + raw[:300]
    if p.scheme not in ("http", "https"):
        return None
    if not p.netloc:
        return "MALFORMED:" + raw[:300]
    path = quote(unquote(p.path), safe="/%:@!$&'()*+,;=-._~") or "/"
    query = quote(p.query, safe="=&%/:+,;@!$'()*-._~[]?")
    return urlunsplit((p.scheme, p.netloc.lower(), path, query, ""))


def load_jsonl(path, key):
    out = {}
    if os.path.exists(path):
        for line in open(path, encoding="utf-8"):
            try:
                r = json.loads(line)
                out[r[key]] = r
            except (ValueError, KeyError):
                pass
    return out


def reg_domain(h):
    parts = (h or "").split(".")
    if len(parts) >= 3 and parts[-2] in ("co", "com", "org", "gov", "ac", "net", "edu") and len(parts[-1]) == 2:
        return ".".join(parts[-3:])
    return ".".join(parts[-2:])


def strip_www(h):
    return h[4:] if h.startswith("www.") else h


def extract(html):
    soup = BeautifulSoup(html, "html.parser")
    links = []
    for tag, attr in (("a", "href"), ("img", "src"), ("script", "src"), ("link", "href"), ("iframe", "src"),
                      ("source", "src"), ("embed", "src"), ("object", "data"), ("area", "href")):
        for el in soup.find_all(tag):
            raw = el.get(attr)
            if raw is None:
                continue
            if tag == "link" and set(el.get("rel") or []) & {"preconnect", "dns-prefetch", "canonical", "alternate", "shortlink"}:
                continue
            if tag in ("a", "area"):
                img = el.find("img")
                text = el.get_text(" ", strip=True) or el.get("title") or el.get("aria-label") or (img.get("alt") if img else "") or ""
            else:
                text = el.get("alt") or el.get("title") or ""
            links.append((raw, tag, " ".join(str(text).split())[:150]))
    title = " ".join(soup.title.get_text().split()) if soup.title else ""
    return title, links


# ---------------------------------------------------------------- spoločná cache externých URL
class ExtCache:
    def __init__(self, path):
        self.path = path
        self.data = load_jsonl(path, "url")
        self.inflight, self.lock = {}, threading.Lock()
        self.f = open(path, "a", encoding="utf-8")
        self.dead = {}  # host -> (error, type): hostiteľ sa nepreložil / odmieta spojenie
        self.hits = 0

    def get(self, url, method_first="HEAD"):
        while True:
            with self.lock:
                if url in self.data:
                    self.hits += 1
                    return self.data[url]
                ev = self.inflight.get(url)
                if ev is None:
                    ev = self.inflight[url] = threading.Event()
                    mine = True
                else:
                    mine = False
            if not mine:
                ev.wait()
                continue
            host = urlsplit(url).hostname or ""
            if host in self.dead:
                r = {"status": None, "final": url, "chain": [], "error": self.dead[host][0],
                     "error_type": self.dead[host][1], "host_dead": True}
            else:
                r = check(url, method_first)
                if r["status"] is None and r.get("error_type") in ("dns", "refused") and len(r["chain"]) == 1:
                    self.dead[host] = (r["error"], r["error_type"])
            rec = {"url": url, **r, "checked_at": time.time()}
            with self.lock:
                self.data[url] = rec
                self.f.write(json.dumps(rec, ensure_ascii=False) + "\n")
                self.f.flush()
                del self.inflight[url]
            ev.set()
            return rec


# ---------------------------------------------------------------- jeden web
class Site:
    def __init__(self, slug, url, out, extra=()):
        self.slug, self.url, self.extra = slug, url, list(extra)  # extra = ďalšie URL subjektov na tom istom webe
        self.D = os.path.join(out, "data", slug)
        self.R = os.path.join(out, slug)
        os.makedirs(self.D, exist_ok=True)
        os.makedirs(self.R, exist_ok=True)
        meta_p = os.path.join(self.D, "site.json")
        self.meta = json.load(open(meta_p)) if os.path.exists(meta_p) else {}
        self.meta_p = meta_p

    def save_meta(self):
        json.dump(self.meta, open(self.meta_p, "w"), ensure_ascii=False, indent=1)

    # -- určenie hostiteľov webu
    def resolve(self):
        if "start" in self.meta:
            self._set_hosts()
            return
        u = self.url if re.match(r"^https?://", self.url) else "http://" + self.url
        r = check(u, "GET")
        if r.get("error_type") == "tls":
            h = urlsplit(r["final"]).hostname
            t = tls_diag(h)
            if t.get("code") in (20, 21):  # neúplný reťazec: web je funkčný v prehliadači, prechádzame ho
                INSECURE_HOSTS.add(h)
                self.meta["tls_insecure"] = {"host": h, **t}
                log(self.slug, "neúplný reťazec certifikátov – prechádzam bez overenia certifikátu", t)
                r = check(u, "GET")
        if r["status"] != 200 and urlsplit(u).hostname and not urlsplit(u).hostname.startswith("www."):
            r2 = check(u.replace("://", "://www.", 1), "GET")
            if r2["status"] == 200:
                r = r2
        if r["status"] != 200 and u.startswith("http://"):  # niektoré weby nemajú port 80 vôbec
            r2 = check("https://" + u[7:], "GET")
            if r2["status"] == 200:
                r = r2
        final = r["final"]
        p = urlsplit(final)
        start = urlunsplit((p.scheme, p.netloc, "/", "", ""))
        names = {urlsplit(c["url"]).hostname for c in r["chain"]} | {p.hostname}
        self.meta.setdefault("subject_checks", {})[self.url] = {"status": r["status"], "final": r["final"], "error": r.get("error")}
        self.meta.update(sovm_url=self.url, start=start, start_status=r["status"], start_error=r.get("error"),
                         start_chain=r["chain"], legacy_hosts=sorted(h for h in names if h and h != p.hostname))
        self.save_meta()
        self._set_hosts()

    def _set_hosts(self):
        h = urlsplit(self.meta["start"]).hostname
        if self.meta.get("tls_insecure"):
            INSECURE_HOSTS.add(self.meta["tls_insecure"]["host"])
        self.crawl_hosts = {h}
        base = strip_www(h)
        self.internal_hosts = {h, base, "www." + base} | set(self.meta.get("legacy_hosts", []))
        for lh in list(self.internal_hosts):
            self.internal_hosts |= {strip_www(lh), "www." + strip_www(lh)}

    def is_internal(self, u):
        return (urlsplit(u).hostname or "") in self.internal_hosts

    # -- fáza 1: crawl
    def crawlable(self, u, qcount):
        p = urlsplit(u)
        if p.hostname not in self.crawl_hosts or FILE_RE.search(p.path):
            return False
        if re.search(r"/(wp-content/uploads|documents?|download|soubory|files|media|images)/", p.path, re.I):
            return False
        if p.query:
            q = parse_qsl(p.query, keep_blank_values=True)
            if any(TRAP_PARAMS.match(k) for k, _ in q) or "disposition" in p.query or "download" in p.query.lower():
                return False
            for k, v in q:
                if k.lower() in ("page", "strana", "p", "offset", "pg") and v.isdigit() and int(v) > MAX_PAGE_NUM:
                    return False
            if qcount[p.path] >= MAX_QUERY_VARIANTS:
                return False
        return True

    def crawl(self):
        st_p = os.path.join(self.D, "crawl_stats.json")
        if os.path.exists(st_p) and json.load(open(st_p)).get("end"):
            return
        start = self.meta["start"]
        host = urlsplit(start).hostname
        rp = robotparser.RobotFileParser()
        try:
            rr = check(urljoin(start, "/robots.txt"), "GET")
            txt = ""
            if rr["status"] == 200:
                g = gate(host); g.wait()
                txt = session().get(rr["final"], timeout=(10, 25)).text
            rp.parse(txt.splitlines())
            rp.modified()  # bez toho can_fetch() vždy vracia False
            cd = rp.crawl_delay(UA)
            if cd:
                gate(host).set_gap(float(cd))
            self.meta["robots"] = {"status": rr["status"], "crawl_delay": cd,
                                   "disallow_lines": sum(1 for l in txt.splitlines() if l.lower().startswith("disallow"))}
        except Exception as e:
            rp.parse([])
            rp.modified()
            self.meta["robots"] = {"error": str(e)[:200]}
        self.save_meta()

        pages_path = os.path.join(self.D, "pages.jsonl")
        done = load_jsonl(pages_path, "url")
        stats = json.load(open(st_p)) if os.path.exists(st_p) else {"start": time.time()}
        seeds = []
        try:
            sm_urls = [urljoin(start, "/sitemap.xml")]
            for _ in range(2):  # sitemap index -> sitemapy (max 20)
                nxt = []
                for su in sm_urls[:20]:
                    rr = check(su, "GET")
                    if rr["status"] != 200:
                        continue
                    gate(host).wait()
                    t = session().get(rr["final"], timeout=(10, 60)).text
                    locs = [l.replace("&amp;", "&").strip() for l in re.findall(r"<loc>([^<]+)</loc>", t)]
                    if "<sitemapindex" in t:
                        nxt += locs
                    else:
                        seeds += locs
                sm_urls = nxt
                if not sm_urls:
                    break
        except Exception as e:
            log(self.slug, "sitemap failed:", str(e)[:100])
        qcount, skipped = Counter(), Counter()
        queue, queued = deque(), set()

        def enqueue(u):
            if not u or u in queued:
                return
            if not self.crawlable(u, qcount):
                if urlsplit(u).hostname in self.crawl_hosts and urlsplit(u).query:
                    skipped["query/trap"] += 1
                return
            if not rp.can_fetch(UA, u):
                skipped["robots"] += 1
                return
            queued.add(u)
            if urlsplit(u).query:
                qcount[urlsplit(u).path] += 1
            queue.append(u)

        if not rp.can_fetch(UA, start):
            log(self.slug, "robots.txt zakazuje prechádzanie webu pre náš User-Agent – web sa neprechádza")
        enqueue(start)
        for x in [self.url] + self.extra:  # konkrétne URL zo SOVM sa prechádzajú prednostne
            x = x if re.match(r"^https?://", x) else "http://" + x
            if urlsplit(x).path not in ("", "/"):
                rx = check(x, "GET")
                self.meta.setdefault("subject_checks", {})[x] = {"status": rx["status"], "final": rx["final"], "error": rx.get("error")}
                enqueue(normalize(rx["final"], rx["final"]))
        self.save_meta()
        for rec in done.values():
            for l in rec.get("links", []):
                if not l["u"].startswith("MALFORMED"):
                    enqueue(l["u"])
        sitemap_seeds = [normalize(start, s) for s in seeds]
        html_pages = sum(1 for r in done.values() if r.get("html"))
        blocked = False
        with open(pages_path, "a", encoding="utf-8") as f:
            while (queue or sitemap_seeds) and html_pages < MAX_PAGES:
                if not queue:
                    while sitemap_seeds and not queue:
                        enqueue(sitemap_seeds.pop(0))
                    continue
                u = queue.popleft()
                if u in done:
                    continue
                res = check(u, "GET", body_hosts=self.crawl_hosts)
                if res.get("error_type") == "blocked" and gate(urlsplit(u).hostname).blocked:
                    blocked = True
                    log(self.slug, "web nás zablokoval – crawl zastavený")
                    break
                rec = {"url": u, "status": res["status"], "final": res["final"], "chain": res["chain"],
                       "error": res.get("error"), "error_type": res.get("error_type"), "links": [], "html": False}
                if "body" in res:
                    title, links = extract(res["body"])
                    rec.update(html=True, title=title)
                    seen = set()
                    for raw, tag, text in links:
                        n = normalize(res["final"], raw)
                        if n and (n, tag, text) not in seen:
                            seen.add((n, tag, text))
                            rec["links"].append({"u": n, "raw": raw[:300], "tag": tag, "text": text})
                done[u] = rec
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
                f.flush()
                if rec["html"]:
                    html_pages += 1
                    for l in rec["links"]:
                        if not l["u"].startswith("MALFORMED"):
                            enqueue(l["u"])
                if len(done) % 100 == 0:
                    log(self.slug, f"crawl {len(done)} staženo, html {html_pages}, fronta {len(queue)}")
        stats.update(end=time.time(), pages_fetched=len(done), html_pages=html_pages, cap=MAX_PAGES,
                     cap_hit=html_pages >= MAX_PAGES and bool(queue or sitemap_seeds), blocked=blocked,
                     queue_left=len(queue), sitemap_seeds=len(seeds), skipped=dict(skipped),
                     robots_disallow_start=not rp.can_fetch(UA, start))
        json.dump(stats, open(st_p, "w"), indent=1)
        log(self.slug, "CRAWL HOTOVO", {k: stats[k] for k in ("pages_fetched", "html_pages", "cap_hit", "blocked")})

    # -- fáza 2: kontrola odkazov
    def link_index(self):
        idx = defaultdict(lambda: {"sources": Counter(), "texts": Counter(), "tags": Counter()})
        for line in open(os.path.join(self.D, "pages.jsonl"), encoding="utf-8"):
            rec = json.loads(line)
            for l in rec.get("links", []):
                e = idx[l["u"]]
                e["sources"][rec["final"] or rec["url"]] += 1
                if l["text"]:
                    e["texts"][l["text"]] += 1
                e["tags"][l["tag"]] += 1
        return idx

    def check_all(self, ext):
        cs_p = os.path.join(self.D, "check_stats.json")
        if os.path.exists(cs_p) and json.load(open(cs_p)).get("done"):
            return
        t0 = time.time()
        idx = self.link_index()
        pages = load_jsonl(os.path.join(self.D, "pages.jsonl"), "url")
        out_path = os.path.join(self.D, "checks.jsonl")
        done = load_jsonl(out_path, "url")
        todo = [u for u in idx if u not in done]
        lock = threading.Lock()
        with open(out_path, "a", encoding="utf-8") as f:
            def write(rec):
                with lock:
                    f.write(json.dumps(rec, ensure_ascii=False) + "\n")
                    f.flush()

            internal, external = [], defaultdict(list)
            for u in todo:
                if u.startswith("MALFORMED:"):
                    write({"url": u, "status": None, "error": "malformed URL", "error_type": "malformed", "chain": []})
                elif SHARE_RE.match(u):
                    write({"url": u, "status": None, "error": "share link – neoveruje sa", "error_type": "skipped_share", "chain": []})
                elif u in pages:
                    p = pages[u]
                    write({"url": u, "status": p["status"], "final": p["final"], "chain": p["chain"],
                           "error": p.get("error"), "error_type": p.get("error_type"), "from_crawl": True})
                elif self.is_internal(u):
                    internal.append(u)
                else:
                    external[urlsplit(u).hostname].append(u)
            log(self.slug, f"odkazy na overenie: interné {len(internal)}, externé {sum(map(len, external.values()))} na {len(external)} hostiteľoch")

            def run_internal():
                for i, u in enumerate(internal, 1):
                    write({"url": u, **check(u)})
                    if i % 200 == 0:
                        log(self.slug, f"interné {i}/{len(internal)}")

            def run_host(urls):
                for u in urls:
                    r = ext.get(u)
                    write({**r, "url": u, "ext_cache": True})

            with ThreadPoolExecutor(1) as ex_i, ThreadPoolExecutor(EXT_THREADS) as ex_e:
                fi = ex_i.submit(run_internal)
                fe = [ex_e.submit(run_host, v) for v in sorted(external.values(), key=len, reverse=True)]
                for x in [fi] + fe:
                    x.result()
        prev = json.load(open(cs_p)) if os.path.exists(cs_p) else {"minutes": 0}
        json.dump({"minutes": prev["minutes"] + (time.time() - t0) / 60, "done": True}, open(cs_p, "w"))
        log(self.slug, "KONTROLA HOTOVÁ")

    def retry(self, ext_retry):
        p = os.path.join(self.D, "checks_retry.jsonl")
        if os.path.exists(p + ".done"):
            return
        checks = load_jsonl(os.path.join(self.D, "checks.jsonl"), "url")
        todo = [u for u, r in checks.items() if not u.startswith("MALFORMED")
                and ((r.get("status") or 0) >= 500 or r.get("error_type") in ("timeout", "connection", "refused", "dns", "tls"))]
        log(self.slug, f"opakovanie {len(todo)} adries po 60 s")
        if todo:
            time.sleep(60)
        lock = threading.Lock()
        with open(p, "w", encoding="utf-8") as out:
            def run(u):
                r = check(u, "GET") if self.is_internal(u) else ext_retry.get(u, "GET")
                with lock:
                    out.write(json.dumps({**r, "url": u}, ensure_ascii=False) + "\n")
                    out.flush()
            by_host = defaultdict(list)
            for u in todo:
                by_host[urlsplit(u).hostname].append(u)
            with ThreadPoolExecutor(EXT_THREADS) as ex:
                list(ex.map(lambda us: [run(u) for u in us], by_host.values()))
        open(p + ".done", "w").close()

    def merged_checks(self):
        checks = load_jsonl(os.path.join(self.D, "checks.jsonl"), "url")
        for u, r in load_jsonl(os.path.join(self.D, "checks_retry.jsonl"), "url").items():
            if u in checks:
                r["first_attempt"] = {k: checks[u].get(k) for k in ("status", "error", "error_type")}
                r["retried"] = True
                checks[u] = r
        return checks

    # -- fáza 3: mŕtve domény a TLS (len DNS/openssl, žiadne ďalšie HTTP požiadavky)
    def diagnose(self):
        p = os.path.join(self.D, "dead_hosts.json")
        if os.path.exists(p):
            return
        checks = self.merged_checks()
        dead_hosts = {urlsplit(u).hostname for u, r in checks.items() if r.get("error_type") == "dns" and not u.startswith("MALFORMED")}
        dom = {d: dns_status(d) for d in sorted({reg_domain(h) for h in dead_hosts if h})}
        hosts = {h: {"host_dns": dns_status(h), "domain": reg_domain(h), "domain_dns": dom[reg_domain(h)]} for h in sorted(x for x in dead_hosts if x)}
        tls_hosts = sorted({urlsplit(r.get("final") or u).hostname for u, r in checks.items() if r.get("error_type") == "tls"} - {None})
        with ThreadPoolExecutor(4) as ex:
            tls = dict(zip(tls_hosts, ex.map(tls_diag, tls_hosts)))
        json.dump(tls, open(os.path.join(self.D, "tls_hosts.json"), "w"), indent=1)
        json.dump(hosts, open(p, "w"), indent=1)

    # -- fáza 4: report
    def classify(self, u, r, dead, tls):
        st, et = r.get("status"), r.get("error_type")
        chain = r.get("chain") or []
        host = urlsplit(u).hostname if not u.startswith("MALFORMED") else ""
        if et == "skipped_share":
            return None
        if et == "blocked":
            return "blocked"
        if et == "malformed":
            return "malformed"
        if et == "dns":
            return "dead_domain_unregistered" if dead.get(host, {}).get("domain_dns") == "NXDOMAIN" else "dns_failure"
        if et == "tls":
            t = tls.get(urlsplit(r.get("final") or u).hostname, {})
            return "tls_incomplete_chain" if t.get("code") in (20, 21) else "tls_error"
        if et == "timeout":
            return "timeout"
        if et == "refused":
            return "connection_refused"
        if et == "redirect_loop":
            return "redirect_loop"
        if st is None:
            return "connection_error"
        if st in (401, 403, 429, 999) or (st == 400 and (host or "").endswith(SOCIAL)):
            return "unverified_blocked"
        if st in (503, 520, 521, 522, 523, 525, 526) and re.search(r"cloudflare|akamai|imperva|incapsula|ddos-guard|sucuri", r.get("server") or "", re.I):
            return "unverified_blocked"
        if st >= 500:
            return "5xx"
        if st >= 400:
            return "4xx"
        if len(chain) > 1:
            final = r["final"]
            if home_like(final) and not home_like(u):
                return "soft404_redirect_to_homepage"
            fh = urlsplit(final).hostname or ""
            if reg_domain(fh) != reg_domain(host):
                if host in self.internal_hosts and fh in self.internal_hosts:
                    return "redirect_legacy_domain"
                return "redirect_other_domain"
            if host in self.internal_hosts - self.crawl_hosts:
                return "redirect_legacy_domain"
            if u.startswith("http://") and final.rstrip("/") == ("https://" + u[7:]).rstrip("/"):
                return "redirect_http_to_https"
            return "redirect_same_domain"
        return None

    def report(self):
        checks, idx = self.merged_checks(), self.link_index()
        rd = lambda n: json.load(open(os.path.join(self.D, n))) if os.path.exists(os.path.join(self.D, n)) else {}
        dead, tls = rd("dead_hosts.json"), rd("tls_hosts.json")
        rows = []
        for u, r in checks.items():
            cat = self.classify(u, r, dead, tls)
            if not cat:
                continue
            e = idx.get(u) or {"sources": Counter(), "texts": Counter(), "tags": Counter()}
            internal = not u.startswith("MALFORMED") and self.is_internal(u)
            rows.append({
                "url": u.replace("MALFORMED:", ""), "scope": "internal" if internal else "external",
                "problem_type": cat, "severity": SEV_LABEL[SEVERITY[cat]],
                "status": r.get("status") if r.get("status") is not None else "",
                "error": (r.get("error") or "")[:200], "final_url": r.get("final") or "",
                "redirect_chain": " -> ".join(f"{h.get('status')} {h['url']}" for h in (r.get("chain") or [])),
                "retried": "yes" if r.get("retried") else "",
                "source_page_count": len(e["sources"]),
                "source_pages": " | ".join(p for p, _ in e["sources"].most_common(10)),
                "anchor_text": " | ".join(t for t, _ in e["texts"].most_common(3)),
                "tags": ",".join(e["tags"]), "_sev": SEVERITY[cat]})
        rows.sort(key=lambda x: (x["_sev"], x["scope"] != "internal", -x["source_page_count"], x["url"]))
        cols = ["url", "scope", "problem_type", "severity", "status", "error", "final_url", "redirect_chain", "retried",
                "source_page_count", "source_pages", "anchor_text", "tags"]
        with open(os.path.join(self.R, "problems.csv"), "w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, cols, extrasaction="ignore")
            w.writeheader()
            w.writerows(rows)
        st = rd("crawl_stats.json")
        cst = rd("check_stats.json")
        n_int = sum(1 for u in checks if not u.startswith("MALFORMED") and self.is_internal(u))
        cnt = Counter((x["problem_type"], x["scope"]) for x in rows)
        summ = {"slug": self.slug, "sovm_url": self.meta.get("sovm_url"), "start": self.meta.get("start"),
                "start_status": self.meta.get("start_status"), "robots": self.meta.get("robots"),
                "html_pages": st.get("html_pages"), "pages_fetched": st.get("pages_fetched"), "cap_hit": st.get("cap_hit"),
                "crawl_blocked": st.get("blocked"), "robots_disallow_start": st.get("robots_disallow_start"),
                "crawl_min": round((st.get("end", 0) - st.get("start", 0)) / 60, 1) if st else None,
                "check_min": round(cst.get("minutes", 0), 1), "links": len(checks), "links_internal": n_int,
                "by_category": {f"{k[0]}|{k[1]}": v for k, v in cnt.items()},
                "by_severity": dict(Counter(x["severity"] for x in rows)),
                "tls_insecure": self.meta.get("tls_insecure"), "subject_urls": self.subject_urls(checks)}
        json.dump(summ, open(os.path.join(self.R, "summary.json"), "w"), ensure_ascii=False, indent=1)
        L = [f"# Kontrola odkazů – {self.meta.get('start')}", "",
             f"Adresa v SOVM: {self.meta.get('sovm_url')}; procházen web **{self.meta.get('start')}**"
             + (f" (přesměrování z {', '.join(self.meta.get('legacy_hosts', []))})" if self.meta.get("legacy_hosts") else "") + ".", "",
             *( [f"- **Certifikát webu: neúplný řetězec** ({self.meta['tls_insecure'].get('text')}) – prohlížeče ho většinou doplní, "
                 "ale část klientů (skripty, starší zařízení, API) se nepřipojí; web byl procházen bez ověření certifikátu"]
               if self.meta.get("tls_insecure") else []),
             f"- HTML stránek prohledáno: **{st.get('html_pages')}** (staženo {st.get('pages_fetched')}), limit {MAX_PAGES}"
             + (" – **limit dosažen**, část webu zůstala neprohledána" if st.get("cap_hit") else ""),
             f"- Unikátních odkazů ověřeno: **{len(checks)}** (interní {n_int}, externí {len(checks) - n_int})",
             f"- Doba: procházení {summ['crawl_min']} min, ověření odkazů {summ['check_min']} min",
             f"- Šetrnost: max. 1 požadavek za {GAP:g} s na server (společně pro všechny kontrolované weby), robots.txt, User-Agent `{UA}`",
             "", "| Kategorie | Závažnost | Interní | Externí |", "|---|---|---:|---:|"]
        for cat in sorted(SEVERITY, key=SEVERITY.get):
            a, b = cnt.get((cat, "internal"), 0), cnt.get((cat, "external"), 0)
            if a or b:
                L.append(f"| {cat} | {SEV_LABEL[SEVERITY[cat]]} | {a} | {b} |")
        L += ["", "## Nejdůležitější nálezy", ""]
        for x in [x for x in rows if x["_sev"] <= 3][:30]:
            L.append(f"- **{x['problem_type']}** ({x['scope']}, {x['status'] or x['error'][:60]}) {x['url']}"
                     + f" — na {x['source_page_count']} str., např. {x['source_pages'].split(' | ')[0]}")
        L += ["", "Úplný seznam: `problems.csv`.", ""]
        open(os.path.join(self.R, "summary.md"), "w", encoding="utf-8").write("\n".join(L))
        return summ

    def subject_urls(self, checks):
        """Stav konkrétnych URL zo SOVM (dôležité pri weboch zdieľaných viacerými subjektmi)."""
        sc, out = self.meta.get("subject_checks", {}), []
        for x in [self.url] + self.extra:
            r = sc.get(x)
            if r is None and x.rstrip("/") == (self.meta.get("sovm_url") or "").rstrip("/"):
                r = {"status": self.meta.get("start_status"), "final": self.meta.get("start"), "error": self.meta.get("start_error")}
            if r is None:
                x0 = x if re.match(r"^https?://", x) else "http://" + x
                r = checks.get(normalize(x0, x0))
            out.append({"sovm_url": x, "status": r.get("status") if r else None,
                        "final": r.get("final") if r else None, "error": (r.get("error") or "")[:120] if r else None})
        return out

    def run(self, ext, ext_retry):
        try:
            self.resolve()
            log(self.slug, "start", self.meta["start"], self.meta.get("start_status"))
            if self.meta.get("start_status") != 200:
                log(self.slug, "úvodná stránka nedostupná – web sa neprechádza", self.meta.get("start_error"))
                return
            self.crawl()
            self.check_all(ext)
            self.retry(ext_retry)
            self.diagnose()
            self.report()
            log(self.slug, "HOTOVO")
        except Exception:
            log(self.slug, "CHYBA\n" + traceback.format_exc())


SEVERITY = {"dead_domain_unregistered": 1, "5xx": 2, "4xx": 2, "dns_failure": 2, "connection_refused": 2,
            "redirect_loop": 2, "malformed": 2, "timeout": 3, "connection_error": 3, "tls_error": 3,
            "soft404_redirect_to_homepage": 3, "tls_incomplete_chain": 4, "unverified_blocked": 5, "blocked": 5,
            "redirect_other_domain": 6, "redirect_same_domain": 7, "redirect_legacy_domain": 7, "redirect_http_to_https": 8}
SEV_LABEL = {1: "critical", 2: "high", 3: "medium", 4: "low", 5: "unverified", 6: "info", 7: "info", 8: "info"}


def home_like(u):
    p = urlsplit(u)
    return p.path.rstrip("/").lower() in ("", "/index", "/index.html", "/index.php", "/default.aspx", "/cs", "/en", "/cz", "/home", "/uvod") and not p.query


def dns_status(name):
    try:
        p = subprocess.run(["dig", "+time=5", "+tries=2", name, "NS"], capture_output=True, text=True, timeout=30)
        m = re.search(r"status: (\w+)", p.stdout)
        return m.group(1) if m else "noanswer"
    except Exception as e:
        return "error " + str(e)[:50]


def tls_diag(h):
    try:
        p = subprocess.run(["openssl", "s_client", "-connect", f"{h}:443", "-servername", h, "-verify_hostname", h],
                           input="", capture_output=True, text=True, timeout=25)
        m = re.search(r"Verify return code: (\d+) \(([^)]*)\)", p.stdout)
        return {"code": int(m.group(1)), "text": m.group(2)} if m else {"code": None, "text": (p.stderr or p.stdout)[-160:].strip()}
    except subprocess.TimeoutExpired:
        return {"code": None, "text": "timeout"}


# ---------------------------------------------------------------- celý beh
def save_run_stats(out, t0, ext, ext_retry):
    p = os.path.join(out, "data", "run_stats.json")
    prev = json.load(open(p)) if os.path.exists(p) else {"runs": [], "requests": {}}
    req = Counter(prev.get("requests", {}))
    with GATES_LOCK:
        gates = list(GATES.values())
    for g in gates:
        req[g.host] += g.count
    blocks = {g.host: {"blocked": g.blocked, "events": g.events} for g in gates if g.events}
    prev_blocks = prev.get("blocks", {})
    for h, b in blocks.items():
        prev_blocks.setdefault(h, {"blocked": False, "events": []})
        prev_blocks[h]["blocked"] |= b["blocked"]
        prev_blocks[h]["events"] += b["events"]
    prev["runs"].append({"start": t0, "end": time.time(), "minutes": round((time.time() - t0) / 60, 1),
                         "ext_cache_hits": ext.hits + ext_retry.hits})
    prev["requests"] = dict(req.most_common())
    prev["blocks"] = prev_blocks
    json.dump(prev, open(p, "w"), indent=1)
    return prev


def overall(out, sites):
    rs = json.load(open(os.path.join(out, "data", "run_stats.json")))
    sums = []
    for s in sites:
        p = os.path.join(s.R, "summary.json")
        if os.path.exists(p):
            sums.append(json.load(open(p)))
    L = [f"# {os.environ.get('REPORT_TITLE', 'Kontrola odkazů na P1 webech')}", "",
         f"Celková doba běhu: {sum(r['minutes'] for r in rs['runs']):.0f} min; požadavků celkem {sum(rs['requests'].values())} "
         f"na {len(rs['requests'])} serverů; zásahů do společné cache externích URL {sum(r.get('ext_cache_hits', 0) for r in rs['runs'])}.", "",
         "| web | HTML stránek | limit | odkazů | critical | high | medium | unverified | crawl min | kontrola min |",
         "|---|---:|---|---:|---:|---:|---:|---:|---:|---:|"]
    for s in sums:
        bs = s["by_severity"]
        L.append(f"| {s['start']} | {s['html_pages']} | {'ano' if s['cap_hit'] else 'ne'}{' **BLOK**' if s.get('crawl_blocked') else ''}{' **robots.txt zakazuje**' if s.get('robots_disallow_start') else ''} | {s['links']} | "
                 f"{bs.get('critical', 0)} | {bs.get('high', 0)} | {bs.get('medium', 0)} | {bs.get('unverified', 0)} | {s['crawl_min']} | {s['check_min']} |")
    bad = [(s["slug"], x) for s in sums for x in s.get("subject_urls") or [] if x.get("status") not in (200, None) or x.get("error")]
    tlsw = [s["start"] for s in sums if s.get("tls_insecure")]
    if bad or tlsw:
        L += ["", "## Adresy ze SOVM a certifikáty", ""]
        L += [f"- {sl}: {x['sovm_url']} → {x['status'] or x['error']} {x.get('final') or ''}" for sl, x in bad]
        L += [f"- {u}: neúplný řetězec certifikátů" for u in tlsw]
    L += ["", "## Blokování (429 / série 403 / Retry-After)", ""]
    if rs.get("blocks"):
        for h, b in rs["blocks"].items():
            L.append(f"- {h}: {'**zablokováno**' if b['blocked'] else 'jen pauza'}, událostí {len(b['events'])}: "
                     + ", ".join(f"{e.get('status', 'blok')}" for e in b["events"][:10]))
    else:
        L.append("- žádné")
    L += ["", "## Nejvíce požadavků na server", ""] + [f"- {h}: {n}" for h, n in list(rs["requests"].items())[:25]]
    open(os.path.join(out, os.environ.get("REPORT_FILE", "SUMMARY.md")), "w", encoding="utf-8").write("\n".join(L) + "\n")


def main():
    cmd, sites_file, out = sys.argv[1], sys.argv[2], sys.argv[3]
    os.makedirs(os.path.join(out, "data"), exist_ok=True)
    sites = []
    for line in open(sites_file, encoding="utf-8"):
        line = line.split("#")[0].strip()
        if line:
            slug, url, *extra = line.split()
            sites.append(Site(slug, url, out, extra))
    if cmd == "report":
        for s in sites:
            s.resolve() if "start" in s.meta else None
            if "start" in s.meta and os.path.exists(os.path.join(s.D, "pages.jsonl")):
                s.report()
        overall(out, sites)
        return
    if not CONTACT:
        sys.exit("Chýba LINKCHECK_CONTACT (e-mail alebo URL do User-Agenta) – ostrý beh sa nespustí.")
    t0 = time.time()
    ext = ExtCache(os.path.join(out, "data", "ext_checks.jsonl"))
    ext_retry = ExtCache(os.path.join(out, "data", "ext_checks_retry.jsonl"))
    stop = threading.Event()

    def periodic():
        while not stop.wait(600):
            with GATES_LOCK:
                top = sorted(GATES.values(), key=lambda g: -g.count)[:5]
            log("run", "požiadavky:", ", ".join(f"{g.host}={g.count}" for g in top),
                "| bloky:", [g.host for g in GATES.values() if g.events])
    threading.Thread(target=periodic, daemon=True).start()
    # najprv sa zistí cieľový web každého subjektu (staré domény presmerúvajú napr. na *.gov.cz);
    # subjekty, ktoré skončia na tom istom webe, sa prechádzajú raz
    with ThreadPoolExecutor(min(len(sites), SITE_PARALLEL)) as ex:
        list(ex.map(lambda s: s.resolve(), sites))
    by_start, uniq = {}, []
    for s in sites:
        k = s.meta.get("start") if s.meta.get("start_status") == 200 else None
        if k and k in by_start:
            first = by_start[k]
            first.extra += [s.url] + s.extra
            first.meta.setdefault("merged", []).append(s.slug)
            first.save_meta()
            log(s.slug, "rovnaký web ako", first.slug, "– prechádza sa raz")
            continue
        if k:
            by_start[k] = s
        uniq.append(s)
    sites = uniq
    try:
        with ThreadPoolExecutor(min(len(sites), SITE_PARALLEL)) as ex:
            list(ex.map(lambda s: s.run(ext, ext_retry), sites))
    finally:
        stop.set()
        save_run_stats(out, t0, ext, ext_retry)
    overall(out, sites)
    log("run", "VŠETKO HOTOVO")


if __name__ == "__main__":
    main()
