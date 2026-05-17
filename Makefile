IMAGE_NAME = polynomial-solver
CONTAINER_NAME = poly-run

build:
	docker build -t $(IMAGE_NAME) .

run: build
	docker run --name $(CONTAINER_NAME) $(IMAGE_NAME)

plot:
	docker cp $(CONTAINER_NAME):/app/solution_plot.png .
	@echo "Plot saved to solution_plot.png"

clean:
	docker rm -f $(CONTAINER_NAME) 2>/dev/null || true

rebuild: clean build

all: clean run plot

help:
	@echo "make build   - Build the Docker image"
	@echo "make run     - Build and run the container"
	@echo "make plot    - Copy the plot out of the container"
	@echo "make clean   - Remove the container"
	@echo "make rebuild - Clean and rebuild the image"
	@echo "make all     - Clean, run, and grab the plot"