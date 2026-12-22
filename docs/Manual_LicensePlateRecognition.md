



# License Plate Recognition
  
Recognizes license plates and obtains vehicle data.  

*Read this in other languages: [English](Manual_LicensePlateRecognition.md), [Português](Manual_LicensePlateRecognition.pr.md), [Español](Manual_LicensePlateRecognition.es.md)*
  
![banner](imgs/Banner_LicensePlateRecognition.png)
## How to install this module
  
To install the module in Rocketbot Studio, it can be done in two ways:
1. Manual: __Download__ the .zip file and unzip it in the modules folder. The folder name must be the same as the module and inside it must have the following files and folders: \__init__.py, package.json, docs, example and libs. If you have the application open, refresh your browser to be able to use the new module.
2. Automatic: When entering Rocketbot Studio on the right margin you will find the **Addons** section, select **Install Mods**, search for the desired module and press install.  

## How to use this module
In order to use this module, you have to connect to your CarCheck account or use your Plate Recognizer account.

https://www.openalpr.com/software/carcheck
https://app.platerecognizer.com/

## Description of the commands

### Connect to CarCheck
  
Connects to CarCheck to be able to interact with API.
|Parameters|Description|example|
| --- | --- | --- |
|secretKey|Secret Key of the API obtain from the webpage.|sk_72bd683k3e20rs2eb4b5e7c4|
|Assign result to variable|Variable where to store the result.|Variable|

### CarCheck | Upload image to analyze
  
Upload an image of a license plate to analyze and get the data from CarCheck
|Parameters|Description|example|
| --- | --- | --- |
|Country|Acronym/abbreviation of the country you want to consult in.|br, us, eu, etc. (one at a time).|
|Path to license plate image|Path to the image that you want to analize.|C:/User/Documents|
|Connection timeout (sec)|Maximum seconds to establish the connection with CarCheck. Default 30.|30|
|Response timeout (sec)|Maximum seconds to wait for the response. Default 300 (5 min). If exceeded, the command raises an error.|300|
|Assign result to variable|Variable where to store the result.|Variable|

### Plate Recognizer | Upload image to analyze
  
Upload an image to analyze in Plate Recognizer
|Parameters|Description|example|
| --- | --- | --- |
|Token|Token of the API assigned to your account.|3a0effff73919f898b69ac65a32dc12347769564|
|Name to upload with|Name to append to the finished upload to Plate Recognizer.|name.jpg|
|Select a file|Path to the image you want to analize.|C:/User/Documents|
|Connection timeout (sec)|Maximum seconds to establish the connection with Plate Recognizer. Default 30.|30|
|Response timeout (sec)|Maximum seconds to wait for the response. Default 300 (5 min). If exceeded, the command raises an error.|300|
|Assign result to variable|Token of the API assigned to your account.|Variable|
