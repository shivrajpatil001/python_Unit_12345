"""Set creation, de-duplication and set operations."""
categories = ["Fiction", "Sci-Fi", "Fiction", "History"]
unique_categories = set(categories)
print("Unique categories:", unique_categories)
unique_categories.add("Biography")
unique_categories.discard("History")
print("After add/discard:", unique_categories)
fiction_readers = {"Aisha", "Ben", "Chen"}
scifi_readers = {"Ben", "Divya"}
print("Union:", fiction_readers | scifi_readers)
print("Intersection:", fiction_readers & scifi_readers)
print("Difference:", fiction_readers - scifi_readers)
print("Membership:", "Fiction" in unique_categories)
