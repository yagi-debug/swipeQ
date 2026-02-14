
import ftplib
import os
import sys

# FTP Credentials
FTP_HOST = "sv16680.xserver.jp"
FTP_USER = "swipeq@swipeq.relumi.jp"
FTP_PASS = "123456xs"

LOCAL_ROOT = r"c:\Users\user\Desktop\swipeQ"

# Upload index.html, CSS, the QUESTION folder, and VIDEOS folder
UPLOAD_LIST = ["index.html", "css/custom_swipe.css", "question", "videos"]

def upload_file(ftp, local_path, remote_file):
    print(f"Uploading {local_path} to {remote_file}...")
    with open(local_path, "rb") as f:
        ftp.storbinary(f"STOR {remote_file}", f)

def upload_directory(ftp, local_dir, remote_dir):
    try:
        ftp.mkd(remote_dir)
        print(f"Created remote directory: {remote_dir}")
    except ftplib.error_perm:
        pass 
    
    ftp.cwd(remote_dir)
    try:
        for item in os.listdir(local_dir):
            if item.startswith("."): continue
            
            local_path = os.path.join(local_dir, item)
            if os.path.isdir(local_path):
                upload_directory(ftp, local_path, item)
            else:
                upload_file(ftp, local_path, item)
    finally:
        ftp.cwd("..")

def main():
    ftp = ftplib.FTP(FTP_HOST)
    try:
        print(f"Connecting to {FTP_HOST}...")
        ftp.login(FTP_USER, FTP_PASS)
        print("Logged in.")
        
        for item in UPLOAD_LIST:
            local_path = os.path.join(LOCAL_ROOT, item)
            if not os.path.exists(local_path):
                print(f"Skipping {item} (Not found)")
                continue

            if os.path.isdir(local_path):
                # For directories like 'question', we upload the whole thing
                upload_directory(ftp, local_path, item)
            else:
                # For files
                remote_name = item
                if "/" in item:
                    # Handle css/custom_swipe.css case
                    # We assume the parent dir exists or we go into it?
                    # The simple logic: if it has a slash, change into dir
                    parts = item.split("/")
                    filename = parts[-1]
                    dirname = parts[0]
                    
                    try:
                        ftp.cwd(dirname)
                    except:
                        ftp.mkd(dirname)
                        ftp.cwd(dirname)
                        
                    upload_file(ftp, local_path, filename)
                    ftp.cwd("..")
                else:
                    upload_file(ftp, local_path, remote_name)
        
        print("Deployment complete.")
        
    except Exception as e:
        print(f"FTP Error: {e}")
    finally:
        try:
            ftp.quit()
        except:
            pass

if __name__ == "__main__":
    main()
