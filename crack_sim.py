#!/usr/bin/env python3


import hashlib
import itertools
import string
import time
import getpass
from multiprocessing import Pool, cpu_count

CHARSET = string.ascii_letters + string.digits  # a-z A-Z 0-9
MAX_LEN = 5  # keep small so it actually finishes fast; raise if you have time


def sha256(pw: str) -> str:
    return hashlib.sha256(pw.encode()).hexdigest()


def search_prefixes(args):
    target_hash, length, prefixes = args
    if length == 1:
        for p in prefixes:
            if sha256(p) == target_hash:
                return p
        return None
    for p in prefixes:
        for rest in itertools.product(CHARSET, repeat=length - 1):
            candidate = p + "".join(rest)
            if sha256(candidate) == target_hash:
                return candidate
    return None


def crack(target_hash: str):
    workers = cpu_count()
    with Pool(workers) as pool:
        for length in range(1, MAX_LEN + 1):
            chunks = [CHARSET[i::workers] for i in range(workers)]
            jobs = [(target_hash, length, chunk) for chunk in chunks]
            for result in pool.imap_unordered(search_prefixes, jobs):
                if result:
                    return result
    return None


def main():
    password = getpass.getpass("Password to simulate: ")
    target_hash = sha256(password)
    print(f"Hashed: {target_hash}")

    start = time.time()
    found = crack(target_hash)
    elapsed = time.time() - start

    if found:
        print(f"Found: '{found}' in {elapsed:.2f}s")
    else:
        print(f"Not found within {MAX_LEN} chars ({elapsed:.2f}s)")


if __name__ == "__main__":
    main()
