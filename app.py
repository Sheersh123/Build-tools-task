import requests
# import ssl
# print(ssl.OPENSSL_VERSION)
def main():
    response = requests.get("https://api.github.com")
    print("status code:", response.status_code)
    print("hello world")
    
if __name__=="__main__":
    main()