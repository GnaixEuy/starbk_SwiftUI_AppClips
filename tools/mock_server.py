"""本地模拟后端：按原 Strapi v3 接口形式提供 /drinks、/orders、/uploads。

数据来自 Shared/Data/Mock/drinks.json，订单只保存在内存里，重启即清空。

用法：
    python3 tools/mock_server.py                    # 商品图返回 404，卡片不显示图片
    python3 tools/mock_server.py --uploads <目录>    # 按分类返回 <目录>/cat_{hottea,frappuccino,hotcoffee,icedcoffee}.png
"""
import argparse
import json
import os
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs

parser = argparse.ArgumentParser(description="starbuck 本地模拟后端")
parser.add_argument("--host", default="127.0.0.1", help="监听地址，真机调试时用 0.0.0.0")
parser.add_argument("--port", type=int, default=1337)
parser.add_argument("--uploads", help="占位商品图目录，可选")
args = parser.parse_args()

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MOCK = os.path.join(REPO, "Shared", "Data", "Mock")

drinks = json.load(open(os.path.join(MOCK, "drinks.json"), encoding="utf-8"))

# 商品图 → 所属分类的占位图
CATEGORY_IMG = {"热茶": "cat_hottea.png", "星冰乐": "cat_frappuccino.png",
                "热咖啡": "cat_hotcoffee.png", "冰咖啡": "cat_icedcoffee.png"}
image_map = {}
for cat in drinks:
    for menu in cat["menus"]:
        for img in menu["image"]:
            urls = [img["url"]] + [f["url"] for f in img.get("formats", {}).values()]
            for u in urls:
                image_map[u] = CATEGORY_IMG.get(cat["name"], "cat_frappuccino.png")


def thumb(menu):
    return menu["image"][0]["formats"]["thumbnail"]["url"]


def by_name(name):
    for cat in drinks:
        for m in cat["menus"]:
            if m["name"] == name:
                return m
    raise KeyError(name)


# 预置三条未支付订单，方便直接看到订单栏
orders = []
for i, (name, milk, size, qty) in enumerate([
    ("醇濃抹茶那堤", "燕麦奶", "1", 1),
    ("濃焦糖咖啡星冰樂", "全脂牛奶", "0", 2),
    ("酸柠浮冷萃", "", "2", 1),
]):
    m = by_name(name)
    orders.append({"id": 900 + i, "menu_id": m["id"], "menu_name": m["name"], "milk_option": milk,
                   "size": size, "price": m["price"], "quantity": qty, "imgUrl": thumb(m),
                   "status": 0, "payvender": "", "created_at": f"2026-12-18T10:0{i}:00.000Z"})
next_id = 1000


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body, ctype="application/json"):
        data = body if isinstance(body, bytes) else json.dumps(body, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _body(self):
        n = int(self.headers.get("Content-Length") or 0)
        return json.loads(self.rfile.read(n) or b"{}")

    def do_GET(self):
        u = urlparse(self.path)
        if u.path == "/drinks":
            return self._send(200, drinks)
        if u.path == "/orders":
            q = parse_qs(u.query)
            res = [o for o in orders if "status" not in q or str(o["status"]) == q["status"][0]]
            res.sort(key=lambda o: o["created_at"], reverse=True)
            return self._send(200, res)
        if u.path.startswith("/uploads/") and args.uploads:
            path = os.path.join(args.uploads, image_map.get(u.path, "cat_frappuccino.png"))
            if os.path.isfile(path):
                return self._send(200, open(path, "rb").read(), "image/png")
        self._send(404, {"error": "not found"})

    def do_POST(self):
        global next_id
        if urlparse(self.path).path != "/orders":
            return self._send(404, {})
        o = self._body()
        o.update(id=next_id, status=o.get("status", 0), created_at="2026-12-18T11:%02d:00.000Z" % (next_id % 60))
        next_id += 1
        orders.append(o)
        self._send(200, o)

    def do_PUT(self):
        oid = int(urlparse(self.path).path.rsplit("/", 1)[-1])
        body = self._body()
        for o in orders:
            if o["id"] == oid:
                o.update({k: v for k, v in body.items() if k != "id"})
                return self._send(200, o)
        self._send(404, {})

    def do_DELETE(self):
        oid = int(urlparse(self.path).path.rsplit("/", 1)[-1])
        for o in list(orders):
            if o["id"] == oid:
                orders.remove(o)
                return self._send(200, o)
        self._send(404, {})

    def log_message(self, fmt, *args):
        sys.stderr.write("%s %s\n" % (self.command, self.path))


print(f"mock server: http://{args.host}:{args.port}", flush=True)
ThreadingHTTPServer((args.host, args.port), Handler).serve_forever()
