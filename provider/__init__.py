# Provider package – ekspor fungsi send_otp dari setiap provider.
from provider.adakami_provider import send_otp as adakami_send_otp
from provider.indosaku_provider import send_otp as indosaku_send_otp
from provider.kredione_provider import send_otp as kredione_send_otp
from provider.rc_provider import send_otp as rc_send_otp
from provider.kreditnavigator_provider import send_otp as kreditnavigator_send_otp
from provider.uangpintar_provider import send_otp as uangpintar_send_otp
from provider.maucash_provider import send_otp as maucash_send_otp
from provider.kredito_provider import send_otp as kredito_send_otp
from provider.kredinesia_provider import send_otp as kredinesia_send_otp
from provider.pinjamindo_provider import send_otp as pinjamindo_send_otp
from provider.bocil_provider import send_otp as bocil_send_otp
from provider.ktakilat_provider import send_otp as ktakilat_send_otp
from provider.duitqu_provider import send_otp as duitqu_send_otp
from provider.cairin_provider import send_otp as cairin_send_otp
from provider.jtcl_provider import send_otp as jtcl_send_otp
from provider.pinhome_provider import send_otp as pinhome_send_otp

__all__ = [
    "adakami_send_otp",
    "indosaku_send_otp",
    "kredione_send_otp",
    "rc_send_otp",
    "kreditnavigator_send_otp",
    "uangpintar_send_otp",
    "maucash_send_otp",
    "kredito_send_otp",
    "kredinesia_send_otp",
    "pinjamindo_send_otp",
    "bocil_send_otp",
    "ktakilat_send_otp",
    "duitqu_send_otp",
    "cairin_send_otp",
    "jtcl_send_otp",
    "pinhome_send_otp",
]
