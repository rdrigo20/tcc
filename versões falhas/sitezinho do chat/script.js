const chatMessages = document.getElementById('chat-messages');
const messageInput = document.getElementById('message-input');
const sendButton = document.getElementById('send-button');

// Adiciona os eventos de clique no botão e de apertar "Enter"
sendButton.addEventListener('click', enviarMensagem);
messageInput.addEventListener('keypress', function(event) {
    if (event.key === 'Enter') {
        enviarMensagem();
    }
});

// Função principal para enviar a mensagem
async function enviarMensagem() {
    const texto = messageInput.value.trim();
    if (texto === '') return;

    // 1. Exibe a mensagem do usuário na tela
    adicionarMensagemNaTela(texto, 'sent');
    messageInput.value = '';

    // 2. AQUI ENTRA A INTEGRAÇÃO COM SUA API PHP
    try {
        // Simulação temporária de resposta (apague quando tiver o PHP)
        setTimeout(() => {
            adicionarMensagemNaTela("Esta é uma resposta simulada. Conecte sua API PHP!", 'received');
        }, 1000);

    } catch (error) {
        console.error('Erro ao conectar com a API:', error);
        adicionarMensagemNaTela("Erro ao enviar mensagem.", 'received');
    }
}

// Função auxiliar para criar o HTML do balão de mensagem e rolar a tela
function adicionarMensagemNaTela(texto, tipo) {
    const divMensagem = document.createElement('div');
    divMensagem.classList.add('message', tipo);
    divMensagem.textContent = texto;
    
    chatMessages.appendChild(divMensagem);
    
    // Rola o chat para a última mensagem
    chatMessages.scrollTop = chatMessages.scrollHeight;
}