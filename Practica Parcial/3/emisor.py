from datagram_modules import MPDU, Datagrama

datagram = Datagrama()

msg = MPDU(
    hdr = {"tipo": "saludo", "emisor": "ProcesoA"},
    sdu = {"mensaje": "Hola desde A", "numero": 42}
)