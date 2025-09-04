import pandas as pd

# Load the email CSV file
df = pd.read_csv("emails.csv")

# Count emails per sender
print("Emails per sender:")
print(df['sender'].value_counts())

# Most common subjects
print("\nTop Subjects:")
print(df['subject'].value_counts().head())

# Detect urgent emails
urgent_words = ['urgent', 'immediate', 'critical', 'help']
df['is_urgent'] = df['subject'].str.lower().apply(lambda x: any(word in x for word in urgent_words))

# Save the result
df.to_csv("output.csv", index=False)
print("\nResults saved to output.csv")
