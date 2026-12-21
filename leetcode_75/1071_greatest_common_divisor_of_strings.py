class Solution(object):
    def gcdOfStrings(self, str1, str2):
        """
        :type str1: str
        :type str2: str
        :rtype: str
        """

        def divide(dividendo,divisor):
            palavra = ""
            while len(palavra) <= len(dividendo):
                if palavra == dividendo:
                    return True
                else:
                    palavra += divisor
            return False

        if(len(str1) < len(str2)):
            str1,str2 = str2,str1


        for i in range(len(str2)):
            if(divide(str1,str2[i:]) and divide(str2,str2[i:])):
                return str2[i:]

        return ""


        