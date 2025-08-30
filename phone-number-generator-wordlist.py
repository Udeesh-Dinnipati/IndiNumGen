#!/usr/bin/env python3
"""
Efficient 10-digit mobile number generator
Generates all possible mobile numbers starting with 6, 7, 8, or 9
Optimized for performance with buffered writing
"""

import itertools
import time
from typing import Generator

def generate_mobile_numbers() -> Generator[str, None, None]:
    """
    Generator that yields all possible 10-digit mobile numbers
    starting with 6, 7, 8, or 9.
    
    Yields:
        str: 10-digit mobile number
    """
    # First digits: 6, 7, 8, 9
    first_digits = ['6', '7', '8', '9']
    
    # Remaining 9 digits: 0-9
    remaining_digits = '0123456789'
    
    # Generate all combinations
    for first_digit in first_digits:
        # Use itertools.product for efficient combination generation
        for combination in itertools.product(remaining_digits, repeat=9):
            yield first_digit + ''.join(combination)

def write_numbers_to_file(filename: str = "mobile_numbers.txt", buffer_size: int = 8192) -> None:
    """
    Write all generated mobile numbers to a file with optimized buffering.
    
    Args:
        filename (str): Output file name
        buffer_size (int): Buffer size for file writing (default: 8KB)
    """
    start_time = time.time()
    count = 0
    
    print(f"Starting generation of mobile numbers...")
    print(f"Output file: {filename}")
    print(f"Buffer size: {buffer_size} bytes")
    print("=" * 50)
    
    try:
        with open(filename, 'w', buffering=buffer_size) as file:
            # Write numbers in batches for better performance
            batch = []
            batch_size = 1000  # Write 1000 numbers at a time
            
            for number in generate_mobile_numbers():
                batch.append(number + '\n')
                count += 1
                
                # Write batch when it reaches batch_size
                if len(batch) >= batch_size:
                    file.writelines(batch)
                    batch = []
                    
                    # Progress indicator every 1 million numbers
                    if count % 1000000 == 0:
                        elapsed_time = time.time() - start_time
                        rate = count / elapsed_time
                        print(f"Generated: {count:,} numbers | "
                              f"Rate: {rate:,.0f} numbers/sec | "
                              f"Elapsed: {elapsed_time:.1f}s")
            
            # Write remaining numbers in batch
            if batch:
                file.writelines(batch)
    
    except IOError as e:
        print(f"Error writing to file: {e}")
        return
    
    end_time = time.time()
    total_time = end_time - start_time
    
    print("=" * 50)
    print(f"Generation completed!")
    print(f"Total numbers generated: {count:,}")
    print(f"Total time: {total_time:.2f} seconds")
    print(f"Average rate: {count/total_time:,.0f} numbers/second")
    print(f"File size: ~{count * 11 / (1024*1024):.1f} MB")  # Approx 11 bytes per number (10 digits + newline)

def estimate_output_size() -> None:
    """
    Estimate the output file size and generation time.
    """
    # Calculate total combinations: 4 * 10^9 = 4,000,000,000
    total_numbers = 4 * (10 ** 9)
    bytes_per_number = 11  # 10 digits + newline character
    total_bytes = total_numbers * bytes_per_number
    
    print("Output Estimation:")
    print(f"Total numbers to generate: {total_numbers:,}")
    print(f"Estimated file size: {total_bytes / (1024**3):.1f} GB")
    print(f"Estimated generation time: ~{total_numbers / 5000000:.0f} minutes at 5M numbers/sec")
    print("Warning: This will create a very large file!")
    print("=" * 50)

def generate_sample(sample_size: int = 10000, filename: str = "mobile_numbers_sample.txt") -> None:
    """
    Generate a smaller sample for testing purposes.
    
    Args:
        sample_size (int): Number of sample numbers to generate
        filename (str): Output file name for sample
    """
    print(f"Generating sample of {sample_size:,} numbers...")
    
    count = 0
    with open(filename, 'w') as file:
        for number in generate_mobile_numbers():
            file.write(number + '\n')
            count += 1
            if count >= sample_size:
                break
    
    print(f"Sample generated: {filename}")
    print(f"Numbers written: {count:,}")

if __name__ == "__main__":
    # Show estimation first
    estimate_output_size()
    
    # Ask user for confirmation
    choice = input("\nChoose an option:\n"
                  "1. Generate ALL numbers (WARNING: ~44GB file)\n"
                  "2. Generate sample (10,000 numbers)\n"
                  "3. Custom sample size\n"
                  "4. Exit\n"
                  "Enter choice (1-4): ").strip()
    
    if choice == '1':
        confirm = input("This will create a ~44GB file. Continue? (y/N): ").strip().lower()
        if confirm == 'y':
            write_numbers_to_file()
        else:
            print("Operation cancelled.")
    
    elif choice == '2':
        generate_sample()
    
    elif choice == '3':
        try:
            size = int(input("Enter sample size: ").strip())
            if size > 0:
                generate_sample(size, f"mobile_numbers_sample_{size}.txt")
            else:
                print("Invalid sample size.")
        except ValueError:
            print("Invalid input. Please enter a number.")
    
    elif choice == '4':
        print("Exiting...")
    
    else:
        print("Invalid choice.")


# Create virtual environment
#python -m venv mobile_generator_env

# Activate it
# Windows:
#mobile_generator_env\Scripts\activate
# Linux/Mac:
#source mobile_generator_env/bin/activate

# Install requirements (will do nothing since file is empty)
#pip install -r requirements.txt
