
import os
from dotenv import load_dotenv
from hindsight_client import Hindsight

load_dotenv()

client = Hindsight(
    base_url=os.getenv("HINDSIGHT_API_URL"),
    api_key=os.getenv("HINDSIGHT_API_KEY")
)

bank_id = os.getenv("HINDSIGHT_BANK_ID")

try:
    client.retain(
        bank_id=bank_id,
        content="Incident: Payment service experienced database connection timeouts. Root cause: connection pool exhaustion. Resolution: increased pool capacity and added connection monitoring."
    )

    print("Memory saved successfully!")

    result = client.recall(
        bank_id=bank_id,
        query="What caused the payment service database timeout?"
    )

    print("\nRecalled memories:")
    for memory in result.results:
        print(memory.text)

except Exception as error:
    print("Connection error:", error)

finally:
    client.close()
