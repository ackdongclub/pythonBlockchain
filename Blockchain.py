import datetime

class Blockchain:

    def __init__(self):
        self.chain = []
        self.create_block(proof = 1, pervious_hash = '0') # genesis block

    def create_block(self, proof, previous_hash):
        # JSON구조의 block 생성
        block = {
            'index' : len(self.chain) + 1,
            'timestamp' : str(datetime.datetime.now()),
            'previous_hash' : previous_hash
        }
        self.chain.append(block)
        return block
