# Map sources and reproduction

[Country layout](../world-tables.md#land-and-maritime-borders) · [Print samples](collections.md) · [Generator](maps.py)

The six profile maps and the regional plate use the same [SVG directory](maps/). The PDFs build from these files offline. This proof covers Denmark, the Faroe Islands, Finland including Åland, Iceland, mainland Norway with coastal islands, and Sweden. Greenland, Svalbard and Jan Mayen are outside the profile set. Neighboring land provides context.

## Data and scope

- Land and boundaries come from [Natural Earth 1:50m](https://www.naturalearthdata.com/downloads/50m-cultural-vectors/), version 5.1.2, public domain. The [1:10m layer](https://www.naturalearthdata.com/downloads/10m-cultural-vectors/) retains small Faroese islands. Capital points use populated places from the same release and [GeoNames for Tórshavn](https://www.geonames.org/2611396/torshavn.html) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [OurAirports](https://ourairports.com/data/) supplies airport coordinates and identifiers. The generator stores the selected points in longitude, latitude order.
- Maritime layers adapted from Flanders Marine Institute (2023), Maritime Boundaries Geodatabase. [Exclusive Economic Zones v12](https://doi.org/10.14284/632), [Territorial Seas v4](https://doi.org/10.14284/633) and [Internal Waters v4](https://doi.org/10.14284/631). See [Marine Regions sources](https://www.marineregions.org/sources.php), [terms](https://www.marineregions.org/disclaimer.php) and [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The proof projects, clips, simplifies and combines these geometries.
- Each map uses a Lambert azimuthal equal-area projection on WGS 84, with north up at the center. Scale bars are approximate. The regional plate is centered at 64° N, 3° E. Profile scales vary. The dot locates the capital and the small endpoint of the aircraft leader locates the airport.
- Thin coastlines and heavy land borders come from the same land geometry. The maps combine internal waters and territorial sea in dark gray and show the rest of each marine zone in light gray. Offshore limits are dashed. Hatching indicates a joint regime on the regional plate. The small maps focus on near waters, so some offshore limits fall outside their frames.
- Generalization hides some narrow channels, islands and short segments. Shorelines from different sources may differ. The database includes estimated lines. The proof does not distinguish legal status segment by segment. Use the competent authorities for navigation or legal limits.

## Regenerating the SVGs

Only a map update needs this step. From the project root, fetch Natural Earth and the [Marine Regions WFS](https://www.marineregions.org/webservices.php) into an ignored directory. The working snapshot was retrieved on 1 January 2027. The live service can change. Check its release numbers before updating the maps and adjust the credits when they change.

```sh
geo=build/spec-review/geo
mkdir -p "$geo"
ne=https://raw.githubusercontent.com/nvkelso/natural-earth-vector/v5.1.2/geojson
curl -fsSL "$ne/ne_50m_admin_0_countries.geojson" -o "$geo/countries.json"
curl -fsSL "$ne/ne_10m_admin_0_countries.geojson" -o "$geo/countries-10m.json"
wfs='https://geo.vliz.be/geoserver/MarineRegions/ows?service=WFS&version=1.0.0&request=GetFeature'
places='iso_ter1%20IN%20(%27DNK%27,%27FRO%27,%27ISL%27,%27SWE%27,%27FIN%27,%27NOR%27,%27ALA%27)'
for layer in eez eez_12nm eez_internal_waters; do
  case "$layer" in
    eez) name=eez ;;
    eez_12nm) name=sea ;;
    eez_internal_waters) name=internal ;;
  esac
  curl -fsSL "$wfs&typeName=MarineRegions:$layer&outputFormat=application/json&CQL_FILTER=$places" -o "$geo/$name.json"
done
uv run docs/spec/examples/maps.py
uv run docs/spec/examples/build_proofs.py
```

Check the coast and maritime limits at A4 size and at high zoom. Inspect islands, scale bars, aligned endpoints, legend samples, joint regimes and the Denmark–Germany land border. Verify that every profile map leads to the regional page. Updating an airport or capital also requires reviewing the source points and leader placement.
