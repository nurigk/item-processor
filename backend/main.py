from openai import OpenAI
from models import *

client = OpenAI()

def process_item(item_text: str) -> ItemDoc:
    """
    Convert item text into structured data using OpenAI's format option.
    
    Args:
        item_text (str): The text of the item to parse
        
    Returns:
        ItemDoc: A structured ItemDoc object
    """
    print("executing prompt")
    response = client.responses.parse(
        model="gpt-4o-mini-2024-07-18",
        input=[
            {
                "role": "system",
                "content": "You are a helpful assistant that converts item text into structured data. Please convert the following items into a structured format."
            },
            {
                "role": "user",
                "content": f"Item text: {item_text}"
            }
        ],
        text_format=ItemDoc
    )
    print("finished items prompt")
    return response.output_parsed 

if __name__ == "__main__":
    # Example recipe text
    sample_list = """
    1. blue denim jacket - top shelf, far left
    2) Red silk scarf middle drawer under belts
    three pairs of black socks stuffed in the back of the 2nd drawer
    Green hiking backpack on the floor behind shoe rack
    Winter gloves (black leather) on the right side of coat hanger
    folded yoga pants bottom shelf next to sweaters
    White t-shirt on hanger, between grey hoodie and plaid shirt
    Pair of tan loafers: shoe rack, row 2
    """
    
    # Process the recipe
    result = process_item(sample_list)
    
    # Print the structured result
    print("\nProcessed Items:")
    for item in result.items:
        print(f"{item.name} {item.quantity} {item.unit} {item.location}")
 
  
