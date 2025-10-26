from supabase import create_client
from dotenv import load_dotenv
import os

# Load .env file
load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

# Debug print
print("SUPABASE_URL:", SUPABASE_URL)
print("SUPABASE_KEY:", SUPABASE_KEY[:5] + "..." if SUPABASE_KEY else None)

if not SUPABASE_URL or not SUPABASE_KEY:
    raise ValueError("SUPABASE_URL or SUPABASE_KEY is not set. Check your .env file!")

# Create Supabase client
supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

def upload_to_supabase(file_path):
    """
    Upload a resume to Supabase Storage and return the public URL.
    """
    file_name = os.path.basename(file_path)

    # Upload to 'resumes' bucket
    res = supabase.storage.from_("resume").upload(file_name, open(file_path, "rb"))

# New Supabase SDK returns an UploadResponse object, so handle it properly
    if hasattr(res, "error") and res.error:
       raise Exception(res.error.message)

# Return public URL for the uploaded file
    public_url = supabase.storage.from_("resume").get_public_url(file_name)
    return {"message": "File uploaded successfully!", "url": public_url}
