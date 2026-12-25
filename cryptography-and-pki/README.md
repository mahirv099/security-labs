# Cryptography and PKI

Lab work on applied cryptography: encrypting data, and using public-key cryptography for confidentiality and for proving who sent something.

## What I did

- **Symmetric encryption with OpenSSL.** Encrypted and decrypted messages from the command line, and looked at why the simple approach is weak: a weak key-derivation step, and no integrity check, so a changed ciphertext isn't detected.
- **PKI and digital certificates.** Worked through how certificates bind an identity to a public key, how a chain of trust up to a certificate authority is verified, and where that trust breaks down.
- **PGP key pairs and digital signatures.** Generated a key pair, exchanged public keys with a partner, and then encrypted-and-signed a file and verified a signed file coming back. This covers both halves of public-key use: encrypting so only the holder of the private key can read it, and signing so the recipient can confirm it really came from me and wasn't altered.

## The point

The thread through all of it is the difference between confidentiality (keeping data secret) and authenticity and integrity (knowing who sent it and that it wasn't changed). Symmetric encryption gives the first; signatures give the second; PKI is what makes the public keys trustworthy at scale.

## Skills

OpenSSL, symmetric vs asymmetric encryption, PKI and X.509 certificates, PGP, digital signatures, and the limits of weak key derivation and missing integrity checks.
