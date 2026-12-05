"""Fixed Atlas 1 selection for The Spice Rush."""


def make_policy(ticks=500):
    # Import after registry initialization. GeneBot uses the registered edge policies.
    from ..atlas.genome import GeneBot

    return GeneBot(
        ticks=ticks,
        genes={
            "class_position": "catch_up",
            "edge_twin_bid": "on",
            "edge_priority_ladder": "on",
            "edge_refinance": "on",
            "edge_local_receipts": "on",
        },
    )
