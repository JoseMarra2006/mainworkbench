import qrcode
import io
import base64

class QRCodeService:
    @staticmethod
    def gerar_qrcode_equipamento(equipamento):
        # Localização fictícia baseada no número da bancada (Bloco 1 a 4)
        # Se bancada 1 -> Bloco 2, Bancada 2 -> Bloco 3, etc (lógica simples de módulo)
        bloco = (equipamento.bench_number % 4) + 1
        
        # Dados que serão embutidos no QR Code
        dados = (
            f"SENAI - Controle de Manutenção\n"
            f"--------------------------------\n"
            f"Equipamento: {equipamento.name}\n"
            f"Código: {equipamento.code}\n"
            f"Marca: {equipamento.brand}\n"
            f"Bancada: {equipamento.bench_number}\n"
            f"Localização: Bloco {bloco}\n"
            f"Status Atual: {equipamento.status}"
        )
        
        # Configuração da geração do QR Code
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        qr.add_data(dados)
        qr.make(fit=True)

        # Cria a imagem
        img = qr.make_image(fill_color="black", back_color="white")
        
        # Converte a imagem para base64 para exibir diretamente no HTML sem salvar em disco
        buffered = io.BytesIO()
        img.save(buffered, format="PNG")
        img_str = base64.b64encode(buffered.getvalue()).decode()
        
        return img_str