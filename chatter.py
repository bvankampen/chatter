#!/usr/bin/python3

import yaml

VERSION="0.1"

def load_config():
    with open("config.yaml", "r") as file:
        config = yaml.safe_load(file)
    return config

class Chatter():

    def __init__(self):
        self.config = load_config()

def main():
    print(f"Chatter version: {VERSION}")
    chatter = Chatter()

if __name__ == "__main__":
    main()

