from requestsTimeouts import DEFAULT_TIMEOUT, request, POST
class PlateRecognitionObj:

    def __init__(self, token):
        self.token = token

    def sendLicensePlate(self, pathToFile, nameToUpload, timeout = DEFAULT_TIMEOUT):
        
        headers = {
            "Authorization": f"Token {self.token}",
        }

        files = {
            "upload": (f"{nameToUpload}.jpg", open(pathToFile, "rb"))
        }
        
        params = {
            "regions": ("br"),
            "mmc" : True
        }

        url = "https://api.platerecognizer.com/v1/plate-reader"
        response = request(POST, url=url, timeout=timeout, service_name="Plate Recognizer", headers=headers, files=files, params=params)

        return response.json()
