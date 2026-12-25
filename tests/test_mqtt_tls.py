"""Keep the vendor's public issuers packaged and TLS validation enabled."""

import hashlib
import ssl

from custom_components.skylink_orbit.orbitclient.client import mqtt_tls_context


def test_mqtt_tls_context_loads_vendor_g5_chain_with_verification():
    context = mqtt_tls_context()
    assert context.verify_mode == ssl.CERT_REQUIRED
    assert context.check_hostname

    fingerprints = {
        hashlib.sha256(cert).hexdigest()
        for cert in context.get_ca_certs(binary_form=True)
    }
    # DigiCert's published SHA-256 fingerprints for the G5 intermediate and root.
    assert {
        "bb320985266f61c5d182724f15cec428a698ed71262b4e097cb11aed8a41aae6",
        "371a00dc0533b3721a7eeb40e8419e70799d2b0a0f2c1d80693165f7cec4ad75",
    } <= fingerprints
