# Firmas digitales

> **Objetivo SY0-701 1.4**: soluciones criptográficas (*digital signatures*). Conecta con el **no repudio** (1.2).

## Qué es

Una técnica criptográfica que garantiza que un mensaje, documento o software:

| Garantía | Significado |
|---|---|
| **Autenticidad** | Lo creó quien dice haberlo creado |
| **Integridad** | No se ha modificado |
| **No repudio** | El remitente **no puede negar** haberlo enviado |

Ejemplo: una empresa envía un contrato en PDF firmado digitalmente. El cliente sabe que viene de la empresa y que nadie lo ha tocado.

## Qué NO es

- **No cifra** la información.
- **No da confidencialidad**: el documento viaja legible; cualquiera que lo tenga puede leerlo.

Si además quieres confidencialidad, hay que **cifrar** el documento además de firmarlo.

## Cómo se crea

1. El remitente calcula el **hash** del mensaje (por ejemplo, SHA-256).
2. **Cifra ese hash con su clave privada** → eso es la firma.
3. Adjunta la firma al documento.
4. Envía documento + firma.

> 💡 Como lacrar un sobre con tu sello personal (tu clave privada): solo tú tienes ese sello.

## Cómo se verifica

1. El receptor separa la firma del documento.
2. Calcula él mismo el **hash** del documento recibido.
3. **Descifra la firma con la clave pública del remitente** → obtiene el hash original.
4. **Compara** los dos hashes:
   - ✅ Iguales → el documento es **íntegro y auténtico**.
   - ❌ Distintos → se modificó o no lo envió quien dice.

Por qué funciona: solo la clave privada del remitente pudo crear una firma que su clave pública descifre correctamente (**autenticidad y no repudio**), y si el documento cambiara, el hash no coincidiría (**integridad**).

## Relación con la PKI

¿Cómo sabes que la clave pública es realmente del remitente? Por su **certificado digital**, firmado por una **Autoridad de Certificación (CA)** de confianza ([PKI y certificados](05-pki-tls-ssl-y-certificados-digitales.md)).

## Estándares y algoritmos

- **DSS** (*Digital Signature Standard*): define cómo generar y verificar firmas (algoritmo DSA).
- Algoritmos de firma: **RSA**, **ECDSA** (curva elíptica), **EdDSA**.
- Hashes: **SHA-256**, **SHA-512**.

## Dónde se usan

- **Firma de código** (*code signing*): actualizaciones y programas firmados por el fabricante.
- Documentos y contratos electrónicos.
- Correo firmado (**S/MIME**).
- Certificados digitales (la CA los firma).
- **DNSSEC** (firma de respuestas DNS).

## 🎯 Claves para el examen

- **Firmar = clave privada del emisor**. **Verificar = clave pública del emisor**.
- Firma = **integridad + autenticidad + no repudio**. **No** confidencialidad.
- Lo que se firma es el **hash** del mensaje, no el mensaje entero.
- Si te preguntan qué garantiza el **no repudio** → **firma digital** (cifrado asimétrico).

## ✅ Autoevaluación

1. ¿Con qué clave verifica el receptor la firma de un documento?
2. Un documento firmado se intercepta y se lee. ¿Ha fallado la firma digital?
3. ¿Qué ocurre en la verificación si alguien cambió una palabra del documento firmado?
4. ¿Por qué el cifrado simétrico no puede ofrecer no repudio?

<details>
<summary>Respuestas</summary>

1. Con la clave pública del remitente.
2. No: la firma no proporciona confidencialidad; para eso habría que cifrarlo.
3. El hash calculado no coincide con el de la firma y la verificación falla.
4. Porque emisor y receptor comparten la misma clave; cualquiera de los dos pudo crear el mensaje.
</details>
