class Solution(object):
    def reverseVowels(self, s):
        """
        :type s: str
        :rtype: str
        """
        
        vogais = [ord(c) for c in "aeiouAEIOU"]
        palavra = list(s)
        esquerda = 0
        direita = len(s) - 1

        while esquerda < direita:

            while esquerda < direita and ord(palavra[esquerda]) not in vogais:
                esquerda += 1
            while esquerda < direita and ord(palavra[direita]) not in vogais:
                direita -= 1

            palavra[esquerda],palavra[direita] = palavra[direita],palavra[esquerda]
            esquerda += 1
            direita -= 1

        return "".join(palavra)

            


