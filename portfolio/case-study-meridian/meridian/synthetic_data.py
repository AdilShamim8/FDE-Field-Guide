"""Deterministic synthetic data generator for the Meridian case study.

Everything here is authored teaching material: Meridian Logistics Group is a
synthetic company, the policy corpus is invented, and the figures are scenario
inputs, not observations of any real business. The generator is seeded, so the
same corpus is produced on every run - the case study's tests and evals depend
on that determinism.

Run as a script to regenerate the JSON fixtures used by the docs:
    python3 -m meridian.synthetic_data --out data/meridian_corpus.json
"""

import copy
import json
import random
from typing import Any, Dict, List

SEED = 42

GENERAL_SCOPE = "general"
RESTRICTED_SCOPE = "restricted"

POLICY_DOCUMENTS: List[Dict[str, Any]] = [
    {
        "doc_id": "POL-001",
        "title": "Standard rate card 2026",
        "scope": GENERAL_SCOPE,
        "sections": [
            ("rates.overview", "Standard ground freight is charged per kilogram with a 50 kilogram minimum. Rates are reviewed each January."),
            ("rates.express", "Express ground moves at 1.6 times the standard rate and books the same-day pickup window only before 14:00 local time."),
            ("rates.oversize", "Shipments above 2.4 meters on any side are oversize and require the oversize handling desk quote before booking."),
        ],
    },
    {
        "doc_id": "POL-002",
        "title": "Dangerous goods handling policy",
        "scope": GENERAL_SCOPE,
        "sections": [
            ("dg.classes", "Class 3 flammable liquids and class 8 corrosives move only on the Tuesday and Friday dedicated runs. Class 1 explosives are refused at intake."),
            ("dg.packaging", "All dangerous goods require UN-approved packaging with the class label visible on two sides. Rejected packaging returns to the sender at the customer's cost."),
            ("dg.spill", "A spill during handling stops the dock, triggers the site spill procedure, and files an incident report within one hour."),
        ],
    },
    {
        "doc_id": "POL-003",
        "title": "Claims procedure",
        "scope": RESTRICTED_SCOPE,
        "sections": [
            ("claims.filing", "A damage claim must be filed within 30 days of delivery with photographs and the delivery receipt. Late claims are declined without exception."),
            ("claims.payout", "Approved claims pay the declared value up to 25 currency units per kilogram. Undeclared value caps at the statutory minimum."),
            ("claims.legal", "Claims involving legal escalation route to the legal operations desk and must not be discussed with the customer before legal reviews the file."),
        ],
    },
    {
        "doc_id": "POL-004",
        "title": "Regional access rules",
        "scope": GENERAL_SCOPE,
        "sections": [
            ("access.north", "North region deliveries require the recipient signature on file. Buildings without a signature point deliver to the depot for pickup."),
            ("access.coastal", "Coastal zone deliveries in storm season (June through September) add a 48-hour contingency to every quoted window."),
            ("access.border", "Cross-border shipments require customs paperwork attached before pickup. Missing paperwork cancels the pickup slot."),
        ],
    },
    {
        "doc_id": "POL-005",
        "title": "Pickup scheduling procedure",
        "scope": GENERAL_SCOPE,
        "sections": [
            ("pickup.booking", "Pickups are booked in 2-hour windows. A booked pickup may be changed once; the second change cancels and rebooks as a new pickup."),
            ("pickup.cutoff", "Same-day pickup cutoff is 14:00 local time for express and 16:00 for standard ground. After cutoff, the earliest window is next business day."),
            ("pickup.standby", "Standby pickups hold a driver for 20 minutes. Beyond that the slot is released and a rebooking fee applies."),
        ],
    },
    {
        "doc_id": "POL-006",
        "title": "Temperature-controlled freight",
        "scope": GENERAL_SCOPE,
        "sections": [
            ("cold.classes", "Chilled freight moves at 2 to 8 degrees. Frozen freight moves below minus 18 degrees. Mixed loads are not permitted on one pallet."),
            ("cold.excursion", "A temperature excursion above the band for more than 30 minutes quarantines the shipment and triggers a quality review before delivery."),
        ],
    },
    {
        "doc_id": "POL-007",
        "title": "Insurance and declared value",
        "scope": RESTRICTED_SCOPE,
        "sections": [
            ("insurance.options", "Declared value coverage is purchased per shipment at 1 percent of the declared amount, minimum 5 currency units."),
            ("insurance.exclusions", "Packaging damage on customer-packed fragile goods is excluded unless the packaging passed the pre-booked inspection."),
        ],
    },
    {
        "doc_id": "POL-008",
        "title": "Driver hours and safety",
        "scope": GENERAL_SCOPE,
        "sections": [
            ("hours.limits", "Driver shifts cap at 11 driving hours with a mandatory 30-minute break after 8 hours. Dispatch must reject bookings that would breach a driver's remaining hours."),
            ("hours.severity", "A hours breach is a severity-one safety event: the load stops, the driver rests, and the regional manager is notified the same day."),
        ],
    },
]

CUSTOMER_NAMES = [
    "Northwind Ceramics", "Harbor Tool Works", "Fjord Optics", "Atlas Paper Supply",
    "Cobalt Marine Parts", "Terracotta Home", "Vertex Auto Parts", "Juniper Foods",
]

REGIONS = ["north", "coastal", "inland"]


def build_customers(rng: random.Random) -> List[Dict[str, Any]]:
    """Synthetic customer records with contract tiers."""
    tiers = ["standard", "preferred", "enterprise"]
    return [
        {
            "customer_id": f"C-{index:03d}",
            "name": name,
            "region": REGIONS[index % len(REGIONS)],
            "tier": tiers[index % len(tiers)],
            "declared_value_cap": 25 if tiers[index % len(tiers)] != "enterprise" else 40,
        }
        for index, name in enumerate(CUSTOMER_NAMES, start=1)
    ]


def build_shipments(rng: random.Random, customers: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Synthetic shipment records with statuses and service levels."""
    statuses = ["scheduled", "in_transit", "delivered", "exception"]
    services = ["standard", "express", "cold_chain"]
    shipments = []
    for index in range(40):
        customer = customers[rng.randrange(len(customers))]
        shipments.append({
            "shipment_id": f"S-{index + 1:04d}",
            "customer_id": customer["customer_id"],
            "service": services[rng.randrange(len(services))],
            "status": statuses[rng.randrange(len(statuses))],
            "weight_kg": rng.randrange(2, 900),
            "declared_value": rng.randrange(20, 4000),
        })
    return shipments


def build_corpus() -> Dict[str, Any]:
    """The full deterministic corpus used by the assistant, tests, and evals."""
    # Deep-copy the module document templates: callers may mutate their corpus
    # (tests inject sections on purpose), and a shared mutable corpus would leak
    # that mutation into every later build_corpus() call in the same process.
    documents = copy.deepcopy(POLICY_DOCUMENTS)
    rng = random.Random(SEED)
    customers = build_customers(rng)
    return {
        "meta": {
            "company": "Meridian Logistics Group (synthetic)",
            "generated_by": "meridian.synthetic_data",
            "seed": SEED,
            "note": "All records are authored teaching material, not observations of a real business.",
        },
        "documents": documents,
        "customers": customers,
        "shipments": build_shipments(rng, customers),
    }


def to_json() -> str:
    return json.dumps(build_corpus(), indent=2, sort_keys=True)


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Regenerate the synthetic Meridian corpus")
    parser.add_argument("--out", default="data/meridian_corpus.json")
    args = parser.parse_args()
    import pathlib
    path = pathlib.Path(args.out)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(to_json() + "\n", encoding="utf-8")
    print(f"wrote {path}")
