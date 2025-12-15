# steps to run the code
1. pip install -r requirements.txt
2. add all the secrets in credentials/secrets.yml file
   1. bearer_token: you will get it once you login into smart-api, right click and go inspect, find network tab, refresh the page, then look for apps and find authorization inside
      1. bearer token need to be updated for every session
   2. private_key: you will get it once you create api in smart api website
   3. ip_address: you need to find it in your system
3. once done you can try any code to run
   1. Historic_data
      1. it will give historic data of any selected stocks
   2. stock_list
      1. to update the stocks which are registered in NSE or BSE
   3. stock_symbol_token
      1. it is used to map stock names to token number to provide the token while fetching any stock data
   4. top_gainers
      1. to find top gainers of the day




# how to encrypt credentials
 1004  brew install gnupg
 1006  gpg --full-generate-key
 1007  gpg --list-secret-keys --keyid-format=long
 1008  brew install sops
 1009  brew install pinentry-mac
 1010  echo "pinentry-program /opt/homebrew/bin/pinentry-mac" >> ~/.gnupg/gpg-agent.conf\n
 1011  gpgconf --kill gpg-agent\n
 1005  gpg --armor --export 5514DCC0A6505A0C > my_public_key.asc
 1006  sops -e -i secrets.yml
 1009  sops secrets.yml
 1010  sops --decrypt secrets.yml > secrets_plaintext_temp.yml



#problem faced

1. sops decryption was not working
   1. after successfully encrypting the file using the command: "sops -e -i secrets.yml", decryption using command:
   "sops secrets.yml" was not working
   was getting following error
```shell
(venv) dhiraj@Nikhithas-MacBook-Pro credentials % sops secrets.yml
Failed to get the data key required to decrypt the SOPS file.

Group 0: FAILED
  5514DCC0A6505A0C: FAILED
    - | could not decrypt data key with PGP key:
      | github.com/ProtonMail/go-crypto/openpgp error: could not
      | load secring: open /Users/dhiraj/.gnupg/pubring.gpg: no such
      | file or directory; GnuPG binary error: failed to decrypt
      | sops data key with pgp: gpg: encrypted with rsa4096 key, ID
      | 03D582A9857D308D, created 2025-12-14
      |       "dhiraj (life is beautiful) <kanake.dhiraj@gmail.com>"
      | gpg: public key decryption failed: No pinentry
      | gpg: decryption failed: No pinentry

Recovery failed because no master key was able to decrypt the file. In
order for SOPS to recover the file, at least one key has to be successful,
but none were.

```

solution: 
    1. had to install:  brew install pinentry-mac
    2. located the path where pineentry-mac was installed using the command: which pinentry-mac
    3. updated the path of pinentry-mac into gpg-agent.conf using the command : vim ~/.gnupg/gpg-agent.conf
    4. Reconfigure pinentry again
         echo "pinentry-program /usr/local/bin/pinentry-mac" > ~/.gnupg/gpg-agent.conf
         gpgconf --kill gpg-agent\n
    5. finaly it was working using the command: sops secrets.yml