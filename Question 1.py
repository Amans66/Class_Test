def create_paginator(items, page_size):
    for i in range(0, len(items), page_size):
        page = []
        for j in range(page_size):
            if i + j < len(items):
                page.append(items[i + j])
        yield page


def main():
    size = int(input("Enter the number of items: "))

    items = []
    for i in range(size):
        items.append(int(input("Enter item: ")))

    page_size = int(input("Enter the page size: "))

    for page in create_paginator(items, page_size):
        print(page)


if __name__ == "__main__":
    main()