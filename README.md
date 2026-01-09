# Organizador de Arquivos em Python

Este é um script simples em Python que organiza automaticamente todos os arquivos em um diretório, movendo-os para pastas que correspondem às suas extensões de arquivo.

## Funcionalidades

-   Verifica todos os arquivos no mesmo diretório onde o script está localizado.
-   Cria uma nova pasta para cada tipo de extensão de arquivo encontrada (ex: `pdf`, `jpg`, `txt`), se a pasta ainda não existir.
-   Move cada arquivo para a pasta correspondente à sua extensão.
-   Arquivos sem extensão são movidos para uma pasta chamada `sem_extensao`.
-   O próprio script `organizador.py` é ignorado e não será movido.

## Como Usar

1.  **Copie o script:**
    Coloque o arquivo `organizador.py` na pasta que você deseja organizar.

2.  **Abra o Terminal:**
    Navegue até essa mesma pasta usando o seu terminal (CMD, PowerShell, etc.).

3.  **Execute o Script:**
    Rode o seguinte comando:
    ```bash
    python organizador.py
    ```

### Exemplo de Uso

**Antes de rodar o script, sua pasta se parece com isso:**
```
.
├── curriculo.pdf
├── foto_perfil.jpg
├── notas.txt
└── organizador.py
```

**Depois de rodar `python organizador.py`, a pasta ficará assim:**
```
.
├── pdf/
│   └── curriculo.pdf
├── jpg/
│   └── foto_perfil.jpg
├── txt/
│   └── notas.txt
└── organizador.py
```

## ⚠️ Aviso

-   Este script **move** os arquivos permanentemente. A ação não pode ser desfeita facilmente.
-   Recomenda-se fazer um **backup** de arquivos importantes antes de executar o script pela primeira vez em um diretório.
-   Execute com cuidado!
