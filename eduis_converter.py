import os
import logging
from pathlib import Path

# Set up logging
logging.basicConfig(filename='converter.log', level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class FrameRateConverter:
    def __init__(self, input_file):
        self.input_file = Path(input_file)
        self.output_file = self.input_file.with_suffix('.converted.EZP')

    def convert(self, target_frame_rate):
        try:
            if not self.input_file.exists():
                raise FileNotFoundError(f"Input file {self.input_file} does not exist.")
            if not self.input_file.suffix == '.EZP':
                raise ValueError("Input file must be an .EZP file.")
            # Dummy conversion process, replace with actual logic
            logging.info(f"Converting {self.input_file} to {target_frame_rate} fps.")
            with open(self.input_file, 'r') as infile:
                data = infile.read()  # Read data from .EZP file
            # Here, you would implement the conversion logic
            with open(self.output_file, 'w') as outfile:
                outfile.write(data)  # Write converted data to output
            logging.info(f"Successfully converted to {self.output_file}.")
        except Exception as e:
            logging.error(f"Error during conversion: {e}")
            raise

if __name__ == '__main__':
    converter = FrameRateConverter('input_file.EZP')  # Replace with actual input file
    converter.convert(30)  # Convert to 30 fps

