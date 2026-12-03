# Geographic reference for the world map

The map uses public-domain [Natural Earth](https://www.naturalearthdata.com/about/terms-of-use/) country geometry from the [natural-earth-vector repository](https://github.com/nvkelso/natural-earth-vector), inspected December 3, 2026. The retrieved upstream HEAD was `ca96624a56bd078437bca8184e78163e5039ad19`.

`world_countries_natural_earth.geojson` retains geometry and four properties (`ADMIN`, `ADM0_A3`, `LABEL_X`, `LABEL_Y`) from the 1:110m countries layer. It adds the Maldives feature from the 1:50m layer because Maldives is absent at 1:110m. No post counts or sentiment targets come from Natural Earth. The dataset SHA-256 is recorded in [map validation](../../reports/final/integration/world_map_validation.json).

Upstream files:

- [Countries at 1:110m](https://raw.githubusercontent.com/nvkelso/natural-earth-vector/ca96624a56bd078437bca8184e78163e5039ad19/geojson/ne_110m_admin_0_countries.geojson)
- [Countries at 1:50m](https://raw.githubusercontent.com/nvkelso/natural-earth-vector/ca96624a56bd078437bca8184e78163e5039ad19/geojson/ne_50m_admin_0_countries.geojson)

The figure omits Antarctica, uses a Mollweide world projection, and supplies a Europe detail view. Boundaries are generalized visual references and do not express a position on disputed territories. All 32 observed country groups have explicit matches; UK includes Scotland, consistent with the existing analysis.
