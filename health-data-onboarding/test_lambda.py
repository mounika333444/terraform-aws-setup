from lambda_function import lambda_handler
import json
import pandas as pd

# Fake event and context
event = {}
context = None

# Run Lambda function
result = lambda_handler(event, context)

# Parse JSON body
data = json.loads(result['body'])

# Convert to DataFrame (table format)
df = pd.DataFrame(data)

# Print as a clean table
print(df)

# Optionally, save back to CSV for verification
df.to_csv("output.csv", index=False)
print("\n✅ Data saved as output.csv")
