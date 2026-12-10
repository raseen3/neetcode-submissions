class Solution:

    def encode(self, strs: List[str]) -> str:
        curr_str = ""
        for e in strs:
            curr_str += str(len(e)) + "#" + e
        print(curr_str)
        return curr_str
    def decode(self, s: str) -> List[str]:
        decode_list = []
        parse_counter = 0
        while parse_counter < len(s):
            ind = s.find("#", parse_counter)
            print(s[parse_counter:ind])
            str_len = int(s[parse_counter:ind])
            parse_counter += str_len + 1 + (ind - parse_counter)
            decode_list.append(s[ind + 1:ind + str_len + 1])

        return decode_list