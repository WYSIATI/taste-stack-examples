"""Offline consistency check for the Nightshift evidence. Python 3.9+, standard library only."""
import hashlib
import json
import math
from collections import Counter
from pathlib import Path
from html.parser import HTMLParser

ROOT = Path(__file__).resolve().parent

def read(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))

def require(condition, message):
    if not condition:
        raise ValueError(message)

class Summary(HTMLParser):
    def __init__(self):
        super().__init__()
        self.totals, self.active = [], False
    def handle_starttag(self, tag, attrs):
        self.active = tag == "dd"
    def handle_endtag(self, tag):
        if tag == "dd":
            self.active = False
    def handle_data(self, data):
        if self.active:
            self.totals.append(int(data.replace(",", "")))

def check(camera, motion, recent_failures=3, shift_failures=32):
    for filename, sha in camera["inputs"].items():
        data = (ROOT / "demo" / "edited" / filename).read_bytes()
        require(hashlib.sha256(data).hexdigest() == sha, f"File changed: {filename}")
    shift = Summary()
    shift.feed((ROOT / "demo/edited/dashboard.html").read_text(encoding="utf-8"))
    total, passed, failed = shift.totals
    require(total == passed + failed and failed == shift_failures, "Shift totals disagree")
    size = camera["sizes"][0]
    start, report, selected = size["states"]
    require([v["name"] for v in size["states"]] == ["home", "all", "failed"], "Unexpected order")
    require(len(report["rows"]) == size["restoreCount"] == 8, "Eight-run window changed")
    def identity(row):
        return row["name"],row["status"],row["why"]
    rows = [identity(row) for row in report["rows"] if row["status"] == "Failed"]
    require(len(rows) == recent_failures, "Recent failures disagree with caption")
    require(rows == list(map(identity, selected["rows"])), "Filter changed the jobs or their causes")
    causes = Counter(r[2] for r in rows)
    require(causes == {"Timeout":2, "Write denied":1}, "Summary does not match reasons")
    encoded = read("encoded.json")["streams"]
    require(len(encoded)==1 and encoded[0]["codec_type"]=="video", "Unexpected track")
    video = encoded[0]
    require((video["width"],video["height"],video["r_frame_rate"]) == (1920,1080,"30/1"), "Unexpected format")
    require(int(video["nb_frames"]) == motion["frames"] == 636, "Duration changed")
    require([click["frame"] for click in motion["clicks"]] == [183,324], "Clicks moved in time")
    errors=[]
    for click in motion["clicks"]:
        x,y,w,h=click["box"]
        dx,dy=click["cursor"]
        error=round(math.hypot(dx-x-w/2,dy-y-h/2),2)
        require(error<=2 and x<=dx<=x+w and y<=dy<=y+h, "Pointer missed measured control")
        errors.append(error)
    require([r["layers"][1][:2] for r in motion["results"]] ==
            [["assets/all.png",1]] + [["assets/failed.png",1]]*3, "Screen change missing")
    for r in motion["results"][1:]:
        x,y,w,h=r["table"]
        require(96<=x and x+w<=1824 and y>=54 and y+h<r["bottomCaption"],"Result table clipped")
    return {"shift_count":total,"shift_failures":failed,"recent_count":len(report["rows"]),
            "recent_failures":len(rows),"reasons":dict(causes),"pointer_error_px":errors,
            "filter_width_at_390_px":round(motion["clicks"][1]["box"][2]*390/1920,1)}

if __name__=="__main__":
    print(json.dumps(check(read("camera-input.json"),read("motion.json")),indent=2))
