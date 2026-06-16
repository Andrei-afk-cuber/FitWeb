from typing import List, Dict, Optional, Any

# parse diet items data function
def parse_diet_item(data: dict) -> List[Optional[Dict[str, Any]]]:
    products = []

    for i in data:
        if i.startswith("product"):
            product_id = i.split("_")[-1]
            weight = data.get(f"weight_{product_id}", 0)

            if not weight:
                continue

            products.append({
                "product": product_id,
                "weight": weight,
            })

    return products