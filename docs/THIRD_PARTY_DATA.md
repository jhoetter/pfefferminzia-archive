# Third-party data and attribution

The insurance master and policy data under `dataset/` comes
from Falk Uebernickel's “Pfefferminzia – synthetischer Lehr-Datensatz” project.

- Upstream: <https://github.com/falkue/Pfefferminzia>
- Origin: merged with its full history into this repository as `dataset/` (snapshot of upstream `main`, `f147e9f4090ecf34325bf1609da1a893986e085c`)
- Data and documents: Creative Commons Attribution 4.0 International
- Generator code: MIT

Attribution required by the upstream licence:

> Pfefferminzia – synthetischer Lehr-Datensatz, Falk Uebernickel, CC BY 4.0

The upstream data lives in the repository folder `dataset/`. The application indexes the
upstream tariff sheets directly. Local operational records and mutable
`workshop_*` claim workflow state do not modify `dataset/`; the latter
references upstream claim IDs but must not be mistaken for imported source
records.

Everything in the upstream project and this workshop extension represents a
fictional company and synthetic teaching data. It contains no real customer or
claim dataset and must not be used for real insurance decisions.
