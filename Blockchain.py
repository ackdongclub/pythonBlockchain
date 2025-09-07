import datetime
import hashlib
import json


class Blockchain:

    def __init__(self):
        self.chain = []
        self.create_block(proof = 1, previous_hash = '0')
        # genesis block

    def create_block(self, proof, previous_hash):
        # JSON구조의 block 생성
        block = {
            'index': len(self.chain) + 1,
            'proof': proof,
            'timestamp': str(datetime.datetime.now()),
            'previous_hash': previous_hash
        }
        self.chain.append(block)
        return block

    def get_previous_block(self): # 가장 마지막 블록을 리턴
        return self.chain[-1]

    def proof_of_work(self, previous_proof):
        new_proof = 1
        check_proof = False

        while check_proof is False:
            hash_operation = hashlib.sha256(str(new_proof**2-previous_proof**2).encode()).hexdigest()
            # hashlib.sha256로 암호화한 문자열을 hexdigest()로 해싱(hashing)한다
            if hash_operation.startswith('0000'): # hash_operation 문자열이 '0000'으로 시작 하면 True
                check_proof = True
            else:
                new_proof += 1

            return new_proof

    def hash(self, block):
        encoded_block = json.dumps(block, sort_keys=True).encode()
        # 생성된 block을 json 문자열로 변환 후 오름차순으로 정렬
        return hashlib.sha256(encoded_block).hexdigest() # 인코딩한 JSON 문자열 암호화 해싱하여 return


blockchain = Blockchain()
previous_block = blockchain.get_previous_block()
previous_proof = previous_block['proof']
proof = blockchain.proof_of_work(previous_proof)
proof_hash = blockchain.hash(previous_block)
block = blockchain.create_block(proof, proof_hash)
print(blockchain.chain)

