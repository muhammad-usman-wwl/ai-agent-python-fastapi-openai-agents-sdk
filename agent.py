"""The ShopAgent: an OpenAI Agents SDK agent with three real tools.
The model line is the only provider-specific part — here it is a
free local model reached through LiteLLM."""
from agents import Agent, function_tool
from agents.extensions.models.litellm_model import LitellmModel

from catalog import ORDERS, PRODUCTS, find_product


@function_tool
def get_price(product: str) -> str:
    """Get the price of a product by name."""
    name = find_product(product)
    if name is None:
        return f"Product not found: {product}"
    return f"{name} costs ${PRODUCTS[name]['price']:.2f}"


@function_tool
def check_stock(product: str) -> str:
    """Check how many units of a product are in stock."""
    name = find_product(product)
    if name is None:
        return f"Product not found: {product}"
    return f"{name}: {PRODUCTS[name]['stock']} in stock"


@function_tool
def place_order(product: str, quantity: int) -> str:
    """Place an order for a product. Fails if stock is short."""
    name = find_product(product)
    if name is None:
        return f"Product not found: {product}"
    if PRODUCTS[name]["stock"] < quantity:
        return (f"Not enough stock for {name}: "
                f"{PRODUCTS[name]['stock']} available")
    PRODUCTS[name]["stock"] -= quantity
    order_id = f"ORD-{1000 + len(ORDERS) + 1}"
    ORDERS.append({"id": order_id, "product": name, "quantity": quantity})
    total = PRODUCTS[name]["price"] * quantity
    return (f"Order {order_id} confirmed: {quantity} x {name} "
            f"for ${total:.2f}")


model = LitellmModel(
    model="openai/qwen2.5:3b",
    base_url="http://127.0.0.1:11434/v1",
    api_key="ollama",
)

agent = Agent(
    name="ShopAgent",
    instructions=(
        "You are the assistant for a small online shop. Always use "
        "your tools to check the catalog before quoting a price or "
        "stock level — never invent a product, a price, or a stock "
        "count. If a product cannot be found, say so plainly. When "
        "an order is placed, always quote its order number. Keep "
        "answers short and friendly."
    ),
    tools=[get_price, check_stock, place_order],
    model=model,
)
