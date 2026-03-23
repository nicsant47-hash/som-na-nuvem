from typing import Any, Text, Dict, List
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher

# Base de dados de soluções
BASE_DE_DADOS = {
    "acesso": {
        "solucao": (
            "Para problemas de acesso, siga os passos:\n"
            "1. Acesse: https://somnanova.com.br/recuperar-senha\n"
            "2. Digite seu e-mail cadastrado\n"
            "3. Verifique sua caixa de entrada e spam\n"
            "4. Clique no link recebido e crie uma nova senha\n"
            "Se o problema persistir, posso te encaminhar para um atendente. 😊"
        ),
        "encaminhar": False,
    },
    "senha": {
        "solucao": (
            "Para redefinir sua senha:\n"
            "1. Acesse o app ou site da Som na Nuvem\n"
            "2. Clique em 'Esqueci minha senha'\n"
            "3. Informe seu e-mail e siga as instruções\n"
            "📧 Verifique também a pasta de spam!"
        ),
        "encaminhar": False,
    },
    "login": {
        "solucao": (
            "Problemas com login? Tente:\n"
            "1. Verifique se o e-mail e senha estão corretos\n"
            "2. Tente redefinir sua senha\n"
            "3. Limpe o cache do aplicativo\n"
            "4. Reinstale o aplicativo se necessário"
        ),
        "encaminhar": False,
    },
    "plano": {
        "solucao": (
            "Nossos planos disponíveis:\n"
            "🎵 Básico – R$ 14,90/mês (1 dispositivo)\n"
            "🎵 Standard – R$ 21,90/mês (2 dispositivos)\n"
            "🎵 Premium – R$ 29,90/mês (até 6 dispositivos)\n\n"
            "Para alterar seu plano acesse:\n"
            "https://somnanova.com.br/meu-plano\n"
            "Ou posso te encaminhar para um atendente!"
        ),
        "encaminhar": False,
    },
    "cancelamento": {
        "solucao": (
            "Para cancelar sua assinatura:\n"
            "1. Acesse sua conta em somnanova.com.br\n"
            "2. Vá em 'Minha Conta' > 'Assinatura'\n"
            "3. Clique em 'Cancelar Assinatura'\n\n"
            "⚠️ O acesso continua até o fim do período pago.\n"
            "Sentiremos sua falta! 😢"
        ),
        "encaminhar": False,
    },
    "upgrade": {
        "solucao": (
            "Para fazer upgrade do plano:\n"
            "1. Acesse somnanova.com.br/meu-plano\n"
            "2. Escolha o novo plano\n"
            "3. Confirme o pagamento\n"
            "A diferença é cobrada proporcionalmente! ✅"
        ),
        "encaminhar": False,
    },
    "aplicativo": {
        "solucao": (
            "Para resolver problemas no aplicativo:\n"
            "1. Feche completamente o app e reabra\n"
            "2. Verifique sua conexão com a internet\n"
            "3. Limpe o cache: Configurações > Apps > Som na Nuvem > Cache\n"
            "4. Atualize o app para a versão mais recente\n"
            "5. Se nada funcionar, reinstale o aplicativo"
        ),
        "encaminhar": False,
    },
    "app": {
        "solucao": (
            "Para resolver problemas no app:\n"
            "1. Feche completamente e reabra\n"
            "2. Verifique sua internet\n"
            "3. Limpe o cache do aplicativo\n"
            "4. Atualize para a versão mais recente\n"
            "5. Reinstale se necessário"
        ),
        "encaminhar": False,
    },
    "pagamento": {
        "solucao": (
            "Para problemas com pagamento, vou te encaminhar para um atendente humano.\n"
            "Questões financeiras precisam de análise especial. 💳\n"
            "Por favor, aguarde..."
        ),
        "encaminhar": True,
    },
    "cobrança": {
        "solucao": (
            "Para contestar uma cobrança, vou te encaminhar para um atendente.\n"
            "Tenha em mãos:\n"
            "📄 Comprovante da cobrança\n"
            "📅 Data da transação\n"
            "Aguarde um momento..."
        ),
        "encaminhar": True,
    },
    "download": {
        "solucao": (
            "Para resolver problemas com downloads:\n"
            "1. Verifique se tem espaço disponível no dispositivo\n"
            "2. Confirme que está conectado ao Wi-Fi\n"
            "3. Certifique-se de ter o plano que permite downloads\n"
            "4. Tente pausar e retomar o download\n"
            "📱 Downloads disponíveis apenas no plano Standard e Premium!"
        ),
        "encaminhar": False,
    },
    "offline": {
        "solucao": (
            "Para usar o modo offline:\n"
            "1. Conecte-se à internet primeiro\n"
            "2. Baixe as músicas/playlists desejadas\n"
            "3. Ative o modo offline nas configurações do app\n"
            "⚠️ O modo offline está disponível nos planos Standard e Premium!"
        ),
        "encaminhar": False,
    },
    "playlist": {
        "solucao": (
            "Problema com playlists? Tente:\n"
            "1. Verifique em 'Minha Biblioteca'\n"
            "2. Faça logout e login novamente\n"
            "3. Aguarde a sincronização (pode levar alguns minutos)\n"
            "4. Verifique sua conexão com a internet\n"
            "Se as playlists ainda não aparecerem, entre em contato conosco!"
        ),
        "encaminhar": False,
    },
    "música": {
        "solucao": (
            "Para problemas ao reproduzir músicas:\n"
            "1. Verifique sua conexão com a internet\n"
            "2. Ajuste a qualidade do streaming nas configurações\n"
            "3. Feche outros aplicativos em segundo plano\n"
            "4. Reinicie o aplicativo\n"
            "🎵 Se o problema persistir, tente reinstalar o app!"
        ),
        "encaminhar": False,
    },
}


class ActionForneceSupporte(Action):

    def name(self) -> Text:
        return "action_fornecer_suporte"

    def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any],
    ) -> List[Dict[Text, Any]]:

        problema = tracker.get_slot("problema")

        if not problema:
            dispatcher.utter_message(
                text=(
                    "Não consegui identificar seu problema. 🤔\n"
                    "Por favor, descreva com mais detalhes, por exemplo:\n"
                    "- 'não consigo acessar minha conta'\n"
                    "- 'quero mudar meu plano'\n"
                    "- 'o aplicativo não funciona'"
                )
            )
            return []

        problema_lower = problema.lower()
        resposta = None

        for chave, dados in BASE_DE_DADOS.items():
            if chave in problema_lower:
                resposta = dados
                break

        if resposta:
            dispatcher.utter_message(text=resposta["solucao"])
            if resposta["encaminhar"]:
                dispatcher.utter_message(
                    text="🔗 Conectando com um atendente humano... Por favor, aguarde."
                )
        else:
            dispatcher.utter_message(
                text=(
                    f"Recebi seu problema: '{problema}'.\n"
                    "Não encontrei uma solução automática para isso. 😕\n"
                    "Vou te encaminhar para um atendente humano que poderá te ajudar melhor!\n"
                    "🔗 Aguarde um momento..."
                )
            )

        return []
