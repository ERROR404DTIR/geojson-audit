#!/usr/bin/env python3
"""Validate common GeoJSON structures and coordinate ranges."""
import argparse,json,math,sys
def pos(p):
 if not isinstance(p,list) or len(p)<2 or not all(isinstance(x,(int,float)) and math.isfinite(x) for x in p):raise ValueError("invalid position")
 if not -180<=p[0]<=180 or not -90<=p[1]<=90:raise ValueError("longitude/latitude out of range")
def walk(x,d):
 if d==0:pos(x);return
 if not isinstance(x,list) or not x:raise ValueError("empty coordinate array")
 for y in x:walk(y,d-1)
def geom(g):
 if not isinstance(g,dict):raise ValueError("geometry must be object")
 t=g.get("type");c=g.get("coordinates");depth={"Point":0,"MultiPoint":1,"LineString":1,"MultiLineString":2,"Polygon":2,"MultiPolygon":3}
 if t=="GeometryCollection":
  for x in g.get("geometries",[]):geom(x)
 elif t in depth:
  walk(c,depth[t])
  if t=="LineString" and len(c)<2:raise ValueError("LineString needs two positions")
  if t=="Polygon":
   for ring in c:
    if len(ring)<4 or ring[0]!=ring[-1]:raise ValueError("polygon ring must contain 4 positions and close")
 else:raise ValueError("unsupported geometry type")
def validate(d):
 t=d.get("type")
 if t=="FeatureCollection":
  if not isinstance(d.get("features"),list):raise ValueError("features must be array")
  for f in d["features"]:validate(f)
 elif t=="Feature":
  if d.get("geometry") is not None:geom(d["geometry"])
 elif t in ("Point","MultiPoint","LineString","MultiLineString","Polygon","MultiPolygon","GeometryCollection"):geom(d)
 else:raise ValueError("unknown GeoJSON type")
def test():
 validate({"type":"Feature","geometry":{"type":"Point","coordinates":[51.4,35.7]}})
 try:validate({"type":"Polygon","coordinates":[[[0,0],[1,0],[1,1],[0,1]]]})
 except ValueError:pass
 else:raise AssertionError("open ring accepted")
 print("geojson-audit self-test: OK")
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument("file",nargs="?");p.add_argument("--self-test",action="store_true");a=p.parse_args()
 if a.self_test:test();return 0
 if not a.file:p.error("provide a GeoJSON file")
 try:
  with open(a.file,encoding="utf-8") as f:d=json.load(f)
  validate(d);print("GeoJSON structure: valid")
 except (OSError,json.JSONDecodeError,ValueError,TypeError) as e:print("invalid:",e,file=sys.stderr);return 2
 return 0
if __name__=="__main__":sys.exit(main())
