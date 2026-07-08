def optimal_hash(S):
    result = 0
    for i in range (len(S)):
        if (S[i] == "A"):
            result += 1 * (5**i)
        elif (S[i] == "G"):
            result += 2 * (5**i)
        elif (S[i] == "T"):
            result += 3 * (5**i)
        elif (S[i] == "C"):
            result += 4 * (5**i)

    return result

def DNAcompare(s1, s2):
    max_length = min(len(s1), len(s2))  # 두 문자열 중 더 짧은 길이를 기준으로 설정
    result = ""
    
    # 길이가 1부터 max_length까지 가능한 모든 substring을 탐색
    for i in range(1, max_length + 1):
        # A: s1에서 길이 i만큼의 substring은 len(s1) - i + 1 개 존재
        for j in range(len(s1) - i + 1):
            # B: s2에서 길이 i만큼의 substring은 len(s2) - i + 1 개 존재
            for k in range(len(s2) - i + 1):
                # 두 substring의 해시값을 비교하여 공통 substring을 찾음
                if optimal_hash(s1[j:j+i]) == optimal_hash(s2[k:k+i]):  # C
                    result = s1[j:j+i]  # D: 공통 substring을 결과로 저장
    
    return result

A="TGTCATGAGAAAAGACAGCCGACACT"
B="AAAAGACAGCCGACACTGTT"
C = "AAGCATAGACACACATTTAAAGGGGGG"
D = "AAGCATATGTACAGACAAATAGA"
print(DNAcompare(C, D))
