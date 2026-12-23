import json,os,sys
S=sys.argv[1]
def load(kind,name):
    d=json.load(open(f"{S}/{kind}/{name}.json",encoding="utf8")); out={}
    if d.get("inherits"): out.update(load(kind,d["inherits"]))
    inc=d.get("include") or []
    for i in ([inc] if isinstance(inc,str) else inc): 
        t=load(kind,i); out.update({k:v for k,v in t.items() if k not in("name","type","from","instantiation","setting_id")})
    out.update({k:v for k,v in d.items() if k not in("include",)}); return out
def dump(kind,name,out,over={}):
    d=load(kind,name); d.update(over); d["from"]="system"; d["inherits"]="" if not over else name
    json.dump(d,open(out,"w"),indent=1); return d
dump("machine","Bambu Lab X1 Carbon 0.4 nozzle","slicer/machine.json")
p=dump("process","0.20mm Standard @BBL X1C","slicer/process.json",{"wall_loops":"4","sparse_infill_density":"20%","sparse_infill_pattern":"gyroid","enable_support":"0","brim_type":"auto_brim"})
f=dump("filament","eSUN PLA+ @BBL X1C","slicer/filament.json")
print({k:p.get(k) for k in("top_shell_layers","bottom_shell_layers","layer_height","wall_loops","sparse_infill_density")}); print(f.get("nozzle_temperature"),f.get("hot_plate_temp"),f.get("filament_type"),f.get("compatible_printers"))
