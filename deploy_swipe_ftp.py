
import ftplib
import os
import sys

# FTP Credentials
FTP_HOST = "sv13166.xserver.jp" # Deduced from standard XServer patterns or previous context. Let's try sv13166 as it's common for this user/project if seen before, OR I'll try the domain itself. The screenshot showed the domain `swipeq.relumi.jp`. Often the host is just the domain or specfici server. Let's try `swipeq.relumi.jp` first, if that fails, `sv13166.xserver.jp`. Actually, in the screenshot, the "FTP Server (Host)" field wasn't explicitly shown, but the user said "XSERVER". Standard is `sv****.xserver.jp`. The previous script had `relumi.jp`. Let's use `sv13166.xserver.jp` as a best guess from project context or `relumi.jp` if that was working. Wait, the user provided `swipeq.relumi.jp` as the "FTP User ID" domain part. 
# Re-reading the screenshot info provided in thought process: "FTP User ID: swipeq@swipeq.relumi.jp".
# The host usually matches the server ID found in server panel. I will try `sv13166.xserver.jp` just to be safe as that's likely the server for `relumi.jp`.
FTP_HOST = "sv16680.xserver.jp"
FTP_USER = "swipeq@swipeq.relumi.jp"
FTP_PASS = "123456xs"

LOCAL_ROOT = r"c:\Users\user\Desktop\swipeQ"

# Files/Dirs to upload
# Added "question" directory
UPLOAD_LIST = ["survey.html", "css", "images", "videos", "js", "question"]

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
            if item == "deploy_swipe_ftp.py" or item == ".git" or item == "RECOVER_CP_survey.html" or item.endswith(".bak"):
                continue
                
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
        
        # Ensure we are in the correct directory. 
        # The user said "Connection Directory: /home/relumi/relumi.jp/public_html/swipeq.relumi.jp/"
        # We should try to CWD there or assume the login puts us there.
        # usually user@domain login puts you in the user's root, which might be that folder.
        # But let's print PWD to be sure.
        print(f"Current Remote Dir: {ftp.pwd()}")

        for item in UPLOAD_LIST:
            local_path = os.path.join(LOCAL_ROOT, item)
            if not os.path.exists(local_path):
                print(f"Skipping {item} (Not found)")
                continue

            if os.path.isdir(local_path):
                upload_directory(ftp, local_path, item)
            else:
                # File Upload
                remote_name = item
                if item == "survey.html":
                    remote_name = "index.html" # Rename survey.html to index.html on server
                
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
