import pandas as pd
import random
from faker import Faker

fake = Faker()

# Sample journals and authors for variety
journals = ["Nature", "Science", "The Lancet", "BMJ", "JAMA", "Cell", "NEJM", "PLOS ONE", "Virology Journal", "Frontiers in Medicine"]
authors_list = ["John Smith", "Jane Doe", "Wei Zhang", "Carlos Lopez", "Amina Yusuf", "Priya Patel", "Igor Petrov", "Fatima Ali"]

data = []
for i in range(50):
    title = f"COVID-19 Research Paper {i+1}: {fake.sentence(nb_words=6)}"
    abstract = fake.paragraph(nb_sentences=3)
    publish_time = fake.date_between(start_date="-5y", end_date="today")
    journal = random.choice(journals)
    authors = ", ".join(random.sample(authors_list, k=random.randint(1, 3)))
    url = fake.url()
    
    data.append([title, abstract, publish_time, journal, authors, url])

# Create DataFrame
df = pd.DataFrame(data, columns=["title", "abstract", "publish_time", "journal", "authors", "url"])

# Save to CSV
df.to_csv("metadata_sample.csv", index=False)
print("✅ Synthetic dataset saved as metadata_sample.csv with 50 rows")
