import ftplib
import os

FTP_HOST = "relumi.jp"
FTP_USER = "swipe@relumi.jp"
FTP_PASS = "123456xs"

def check_files():
    ftp = ftplib.FTP(FTP_HOST)
    try:
        print(f"Connecting to {FTP_HOST}...")
        ftp.login(FTP_USER, FTP_PASS)
        print("Logged in.")
        
        # Try to navigate to the target path used in deploy script
        target_path = "/home/relumi/relumi.jp/public_html/swipe.relumi.jp"
        try:
            ftp.cwd(target_path)
            print(f"Navigated to {target_path}")
        except:
            print(f"Could not navigate to {target_path}. Trying fallback...")
            # Fallback logic from deploy script
            try:
                ftp.cwd("relumi.jp/public_html/swipe.relumi.jp")
                print("Navigated to relumi.jp/public_html/swipe.relumi.jp")
            except:
                print("Could not navigate to fallback either.")
                print(f"PWD: {ftp.pwd()}")

        print("Uploading verify_timestamp.txt...")
        with open("verify_timestamp.txt", "rb") as f:
            ftp.storbinary("STOR verify_timestamp.txt", f)
        
        print("Listing files in current remote directory:")
        ftp.dir()
        
        print("\nChecking css/custom_swipe.css:")
        try:
             ftp.cwd("css")
             ftp.dir("custom_swipe.css")
        except Exception as e:
             print(f"Could not check CSS: {e}")

        
    except Exception as e:
        print(f"Error: {e}")
    finally:
        ftp.quit()

if __name__ == "__main__":
    check_files()
