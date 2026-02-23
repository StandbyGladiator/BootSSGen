from textnode import *
print("Hello World")

def main():
    testnode = TextNode("This is some anchor text", TextType.LINKS, "https://www.something")
    print(f"Test node is {testnode}")


main()
