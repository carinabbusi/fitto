# Requisitos e User Stories do Fitto

## Requisitos funcionais

| ID | Requisito | Prioridade |
|---|---|---|
| RF01 | O sistema deve permitir que a consumidora crie uma conta com nome, e-mail e senha | Essencial |
| RF02 | O sistema deve permitir login com e-mail e senha | Essencial |
| RF03 | O sistema deve permitir que a usuária faça logout | Essencial |
| RF04 | O sistema deve permitir cadastrar busto, tórax, cintura, quadril, coxa e número de calçado | Essencial |
| RF05 | O sistema deve validar as medidas (somente números, em cm, dentro de faixas plausíveis) | Essencial |
| RF06 | O sistema deve gerar um código de acesso único para as medidas da usuária | Essencial |
| RF07 | O sistema deve exibir as medidas cadastradas e o código no painel da usuária | Essencial |
| RF08 | O sistema deve permitir excluir as medidas, invalidando o código | Essencial |
| RF09 | O sistema deve permitir excluir a conta e todos os dados da usuária | Essencial |
| RF10 | O sistema deve disponibilizar uma API que retorna as medidas a partir do código | Essencial |
| RF11 | O sistema deve disponibilizar documentação da API para lojistas | Importante |
| RF12 | O sistema deve permitir gerar um novo código, invalidando o anterior | Desejável |
| RF13 | O sistema deve permitir editar as medidas | Desejável |
| RF14 | O sistema deve exibir uma silhueta 2D proporcional às medidas cadastradas | Desejável |

## Requisitos não funcionais

| ID | Categoria | Requisito |
|---|---|---|
| RNF01 | Segurança | Senhas armazenadas com hash (bcrypt), autenticação por token (JWT) e comunicação via HTTPS |
| RNF02 | Privacidade (LGPD) | A API retorna apenas as medidas, sem nome ou e-mail; a exclusão apaga os dados de forma definitiva |
| RNF03 | Usabilidade | Interface responsiva, com boa experiência no celular |
| RNF04 | Desempenho | A API deve responder em até 1 segundo |

## User Stories

### US01 Criar conta (RF01)

Como **consumidora**, eu quero **criar uma conta com nome, e-mail e senha**, para **guardar minhas medidas com segurança**.

Critérios de aceite:
- Com todos os campos válidos, a conta é criada e sou levada ao cadastro de medidas
- Se o e-mail já existir, o sistema exibe um aviso
- A senha deve ter no mínimo 8 caracteres

### US02 Fazer login (RF02)

Como **consumidora**, eu quero **entrar com e-mail e senha**, para **acessar minhas medidas**.

Critérios de aceite:
- Com dados corretos, sou levada ao meu painel
- Com dados errados, aparece "e-mail ou senha inválidos", sem indicar qual campo errou

### US03 Fazer logout (RF03)

Como **consumidora**, eu quero **sair da minha conta**, para **que ninguém use meu acesso**.

Critérios de aceite:
- Ao clicar em sair, volto para a tela de login
- Depois de sair, não consigo acessar o painel sem logar novamente

### US04 Cadastrar medidas (RF04)

Como **consumidora**, eu quero **registrar busto, tórax, cintura, quadril, coxa e número de calçado**, para **ter todas as minhas medidas em um só lugar**.

Critérios de aceite:
- Ao salvar com todos os campos preenchidos, as medidas aparecem no painel
- Campos vazios impedem o envio e são destacados

### US05 Validar medidas (RF05)

Como **consumidora**, eu quero **ser avisada se digitar um valor errado**, para **não salvar medidas absurdas**.

Critérios de aceite:
- Só são aceitos números, em centímetros
- Valores fora da faixa plausível (ex.: cintura de 5 cm) exibem um aviso e não são salvos

### US06 Gerar código (RF06)

Como **consumidora**, eu quero **receber um código único**, para **informá-lo nas lojas online**.

Critérios de aceite:
- Ao salvar as medidas, um código de 8 caracteres é gerado automaticamente
- O código nunca se repete entre usuárias

### US07 Ver meu painel (RF07)

Como **consumidora**, eu quero **ver minhas medidas e meu código**, para **consultá-los quando precisar**.

Critérios de aceite:
- O painel exibe as seis medidas e o código
- Existe um botão para copiar o código

### US08 Excluir medidas (RF08)

Como **consumidora**, eu quero **apagar minhas medidas**, para **ter controle sobre meus dados**.

Critérios de aceite:
- O sistema pede confirmação antes de apagar
- Após apagar, o código deixa de funcionar na API

### US09 Excluir conta (RF09)

Como **consumidora**, eu quero **excluir minha conta**, para **não deixar meus dados no sistema**.

Critérios de aceite:
- Após confirmar, conta, medidas e códigos são apagados definitivamente
- Não consigo mais fazer login com aquele e-mail e senha

### US10 Consultar medidas pela API (RF10)

Como **lojista**, eu quero **buscar as medidas pelo código da cliente**, para **sugerir o tamanho certo**.

Critérios de aceite:
- Com código válido, a API retorna as seis medidas (status 200), sem nome nem e-mail
- Com código inválido ou excluído, retorna "código não encontrado" (status 404)

### US11 Documentação da API (RF11)

Como **desenvolvedor de uma loja**, eu quero **uma documentação clara da API**, para **integrá-la rapidamente**.

Critérios de aceite:
- Existe uma página com os endpoints, exemplos de requisição e de resposta
- A documentação pode ser testada direto no navegador (Swagger)

### US12 Gerar novo código (RF12)

Como **consumidora**, eu quero **trocar meu código**, para **cortar o acesso de lojas antigas**.

Critérios de aceite:
- Ao gerar um novo código, o anterior deixa de funcionar imediatamente
- O painel passa a exibir o novo código

### US13 Editar medidas (RF13)

Como **consumidora**, eu quero **atualizar minhas medidas**, para **mantê-las corretas se meu corpo mudar**.

Critérios de aceite:
- Ao salvar a edição, o painel e a API mostram os novos valores
- O código continua o mesmo

### US14 Ver minha silhueta (RF14)

Como **consumidora**, eu quero **ver uma silhueta desenhada a partir das minhas medidas**, para **visualizar minhas proporções de forma simples**.

Critérios de aceite:
- O painel exibe uma silhueta 2D cujas larguras de busto, cintura e quadril são proporcionais às medidas
- Ao editar as medidas, a silhueta é atualizada

## Atualizações da Fase 2

Todas as user stories acima foram implementadas. Ajustes feitos durante o desenvolvimento:

| US | Ajuste |
|---|---|
| US01 | Erros exibidos em cada campo e aceite dos termos de uso (LGPD) obrigatório |
| US02 | Sessão mantida por cookie HttpOnly com token JWT válido por 7 dias |
| US03 | Botão Sair em Minha conta; a tela de login confirma a saída |
| US04 | Aceita vírgula ou ponto como separador decimal |
| US05 | Mensagens de campo obrigatório, apenas números e valor fora da faixa |
| US06 | Código sem caracteres parecidos (0/O, 1/I/L) |
| US09 | Exige a senha para confirmar a exclusão |
| US10 | Retorna 422 para formato inválido, aceita minúsculas e registra cada consulta |
| US11 | Página de documentação própria, além do Swagger |
| US12 | Tela de confirmação; códigos antigos ficam guardados como revogados |

### US15 Testar código no portal (nova)

Como **lojista**, eu quero **testar um código no portal**, para **ver o retorno antes de integrar a API**.

Critérios de aceite:
- Com código válido, o portal mostra as medidas
- Com código inválido ou revogado, aparece a mensagem de código não encontrado

### US16 Minha conta (nova)

Como **consumidora**, eu quero **uma área com meus dados**, para **sair ou excluir minha conta**.

Critérios de aceite:
- A tela mostra nome e e-mail
- A partir dela consigo sair e excluir a conta
