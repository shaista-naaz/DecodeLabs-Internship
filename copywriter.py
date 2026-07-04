product = input("Enter Product Name: ")
platform = input("Enter Platform: ")
tone = input("Enter Tone: ")

print("\n--- Marketing Copy ---")

if platform.lower() == "instagram":
    print(f" Discover {product}! Stay ahead with this amazing product. Perfect for your lifestyle. #Trending #{product}")

elif platform.lower() == "linkedin":
    print(f"{product} is designed to deliver excellent results with a {tone} approach. Ideal for professionals and businesses.")

elif platform.lower() == "email":
    print(f"Dear Customer,\n\nIntroducing {product}. Experience quality and innovation with a {tone} touch.\n\nRegards,\nMarketing Team")

else:
    print(f"Discover {product}! Perfect for {platform} with a {tone} tone.")