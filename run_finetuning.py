import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("The api is not valid. Fix it and try again")

client = OpenAI(api_key=api_key)

def upload_file(filename="training_data.jsonl"):
    print(f"Uploading the file '{filename}' for the OpenAI")

    try:
        response = client.files.create(
            file=open(filename, "rb"),
            purpose="fine-tune"
        )
        print(f"The file upload was successfully completed. File ID: {response.id}")
        return response.id
    except Exception as e:
        print(f"An upload error ocurred on the file: {e}")
        return None

def create_finetuning_job(training_file_id):
    print(f"Creating the fine-tuning job with the file ID: {training_file_id}")
    
    try:
        response = client.fine_tuning.jobs.create(
            training_file=training_file_id,
            model= "gpt-3.5-turbo"
        )
        print(f"The fine-tuning job successfully created. Job ID: {response.id}")
        return response.id
    except Exception as e:
        print(f"An error ocurred while creating the gfine-tuning job: {e}")
        return None


if __name__ == "__main__":
    file_id = upload_file()
    if file_id:
        create_finetuning_job(file_id)