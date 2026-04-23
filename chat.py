import pandas as pd

# read the csv file
df=pd.read_csv("health_data.csv")

print("HealthBot: Hi I'm a simple bot. Ask me about a symptom or say quit.")

while True:

    user_text=input("\nyou: ").lower()

    if(user_text=="quit"):
        print("HealthBot: Goodbye, stay healthy.")
        break

    found_answer=False

    for index, row in df.iterrows():

        keywords_list=str(row["Keywords"]).split(",")

        for word in keywords_list:
            clean_word=word.strip().lower()
           
            if (clean_word==user_text):
                print("Healthbot: ",row["Response"])
                found_answer=True
                break

        if found_answer:
            break
    
    if not found_answer:
        print("HealthBot: I don't know that one, Try asking about fever or diet")