class YouTubeChannel:

  def __init__(self, name):
    self.name = name
    self.subscribers = 0

  def subscribe(self):
    self.subscribers += 1
    print(f"Thanks for subscribing! Total: {self.subscribers}")

  def unsubscribe(self):
    if self.subscribers > 0:
      self.subscribers -= 1
    print(f"Unsubscribed. Total: {self.subscribers}")

  def show(self):
    print(f"{self.name} has {self.subscribers} subscribers")


# Example usage:
# channel = YouTubeChannel("TechTutorials")
# channel.show()  # TechTutorials has 0 subscribers
# channel.subscribe()  # Thanks for subscribing! Total: 1
# channel.subscribe()  # Thanks for subscribing! Total: 2
# channel.unsubscribe()  # Unsubscribed. Total: 1
# channel.show()  # TechTutorials has 1 subscribers