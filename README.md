# geojson-audit

Validate common GeoJSON structures offline. Checks coordinate nesting, finite values, longitude/latitude bounds and Polygon ring closure.

![Python](https://img.shields.io/badge/Python-3.9%2B-blue) ![MIT](https://img.shields.io/badge/license-MIT-green)

![Geometry](assets/geo.svg)

## Usage
```bash
python3 main.py districts.geojson
python3 main.py --self-test
```
A compact structural checker, not full RFC 7946 conformance. It does not reproject coordinates or detect polygon self-intersections.

## Contributing
Add positive and negative fixtures for each geometry type.

## License
MIT — see [LICENSE](LICENSE).
