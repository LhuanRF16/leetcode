class Solution(object):
    def mergeAlternately(self, word1, word2):
        """
        :type word1: str
        :type word2: str
        :rtype: str
        """
        i = 0
        j = 0
        resultado = []

        while i < len(word1) and j < len(word2):
            resultado.append(word1[i])
            i += 1
            resultado.append(word2[j])
            j += 1
        
        if i == len(word1):
            while j < len(word2):
                resultado.append(word2[j])
                j += 1
        else:
            while i < len(word1):
                resultado.append(word1[i])
                i += 1

        resultado = "".join(resultado)

        return resultado
        