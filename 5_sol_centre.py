def centre_text(*args):
    # text = ""
    # for arg in args:
    #     text += str(arg) + " "
    # text = "-".join(args)
    # text = "-".join([str(arg) for arg in args]) list comprehension: with square brackets
    text = "-".join(str(arg) for arg in args)     # Generator       : with normal brackets
    left_margin = (80 - len(text)) // 2
    print(" " * left_margin, text)


# call the function

centre_text("spam and eggs")
centre_text("I love to eat eggs and bread and you?")
centre_text(12)
centre_text("Today is the 1st day in work, I be home by 7 oclock")
