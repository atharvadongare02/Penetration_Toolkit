import hashlib

def generate_hash(text):

    md5_hash = hashlib.md5(text.encode()).hexdigest()

    sha256_hash = hashlib.sha256(text.encode()).hexdigest()

    print("\nMD5:")
    print(md5_hash)

    print("\nSHA256:")
    print(sha256_hash)