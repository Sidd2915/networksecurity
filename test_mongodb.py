from pymongo import MongoClient
uri = "mongodb+srv://siddharthashriwastav_db_user:Leomessi10@cluster0.8b4pcps.mongodb.net/"
client = MongoClient(uri)
try:
    client.admin.command("ping")
    print("Connected successfully")
    client.close()

except Exception as e:
    raise Exception(
        "The following error occurred: ", e)