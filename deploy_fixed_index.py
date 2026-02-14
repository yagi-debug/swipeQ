
import ftplib
import os
import sys

# FTP Credentials
FTP_HOST = "sv16680.xserver.jp"
FTP_USER = "swipeq@swipeq.relumi.jp"
FTP_PASS = "123456xs"

LOCAL_ROOT = r"c:\Users\user\Desktop\swipeQ"

# Only upload the fixed index.html and CSS
UPLOAD_LIST = ["index.html", "css/custom_swipe.css"]

def upload_file(ftp, local_path, remote_file):
    print(f"Uploading {local_path} to {remote_file}...")
    with open(local_path, "rb") as f:
        ftp.storbinary(f"STOR {remote_file}", f)

def main():
    ftp = ftplib.FTP(FTP_HOST)
    try:
        print(f"Connecting to {FTP_HOST}...")
        ftp.login(FTP_USER, FTP_PASS)
        print("Logged in.")
        
        # Verify PWD
        print(f"Current Remote Dir: {ftp.pwd()}")
        
        # Upload index.html -> index.html
        local_index = os.path.join(LOCAL_ROOT, "index.html")
        if os.path.exists(local_index):
            upload_file(ftp, local_index, "index.html")
        else:
            print("Error: index.html not found locally!")

        # Upload CSS -> css/custom_swipe.css
        local_css = os.path.join(LOCAL_ROOT, "css", "custom_swipe.css")
        if os.path.exists(local_css):
            # Ensure remote css dir exists or chdir into it?
            # Better to just use full path if server supports it, or chdir.
            # Safe way:
            try:
                ftp.cwd("css")
            except:
                ftp.mkd("css")
                ftp.cwd("css")
            
            upload_file(ftp, local_css, "custom_swipe.css")
            ftp.cwd("..") # Go back to root
        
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
