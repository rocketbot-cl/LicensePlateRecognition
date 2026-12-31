



# License Plate Recognition
  
Reconhece placas de veículos e obtém os dados do veículo.  

*Read this in other languages: [English](Manual_LicensePlateRecognition.md), [Português](Manual_LicensePlateRecognition.pr.md), [Español](Manual_LicensePlateRecognition.es.md)*
  
![banner](imgs/Banner_LicensePlateRecognition.png)
## Como instalar este módulo
  
Para instalar o módulo no Rocketbot Studio, pode ser feito de duas formas:
1. Manual: __Baixe__ o arquivo .zip e descompacte-o na pasta módulos. O nome da pasta deve ser o mesmo do módulo e dentro dela devem ter os seguintes arquivos e pastas: \__init__.py, package.json, docs, example e libs. Se você tiver o aplicativo aberto, atualize seu navegador para poder usar o novo módulo.
2. Automático: Ao entrar no Rocketbot Studio na margem direita você encontrará a seção **Addons**, selecione **Install Mods**, procure o módulo desejado e aperte instalar.  



## Como utilizar este módulo
Para utilizar este módulo, tem de iniciar sessão na sua conta CarCheck ou utilizar a sua conta Plate Recognizer.

https://www.openalpr.com/software/carcheck
https://app.platerecognizer.com/


## Descrição do comando

### Conectar ao CarCheck
  
Conecta ao CarCheck para interagir com a API.
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|secretKey|Secret Key da API obtida na página.|sk_72bd683k3e20rs2eb4b5e7c4|
|Atribuir resultado à variável|Variável onde atribuir o resultado.|Variável|

### CarCheck | Enviar imagem para analisar
  
Envia uma imagem para analisar a placa e obter os dados do veículo do CarCheck.
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|País|Sigla do país que deseja consultar.|br, us, eu, etc. (um de cada vez).|
|Caminho onde está a imagem da placa|Caminho para a imagem que deseja analisar.|C:/Usuário/Documentos|
|Tempo para conectar (seg)|Segundos máximos para estabelecer a conexão com o CarCheck. Padrão 30.|30|
|Tempo máximo de resposta (seg)|Segundos máximos de espera da resposta. Padrão 300 (5 min). Se excedido, o comando gera um erro.|300|
|Atribuir resultado à variável|Variável onde atribuir o resultado.|Variável|

### Plate Recognizer | Enviar imagem para analisar
  
Enviar uma imagem para analisar no Plate Recognizer
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|Token|Token da API atribuído à conta.|3a0effff73919f898b69ac65a32dc12347769564|
|Nome com o qual enviar|Nome que será adicionado ao envio no painel do Plate Recognizer.|nome.jpg|
|Selecionar um arquivo|Caminho para o arquivo que deseja analisar.|C:/Usuário/Documentos|
|Tempo para conectar (seg)|Segundos máximos para estabelecer a conexão com o Plate Recognizer. Padrão 30.|30|
|Tempo máximo de resposta (seg)|Segundos máximos de espera da resposta. Padrão 300 (5 min). Se excedido, o comando gera um erro.|300|
|Atribuir resultado à variável|Token da API atribuído à conta|Variável|
