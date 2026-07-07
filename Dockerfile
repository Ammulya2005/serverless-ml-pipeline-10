FROM public.ecr.aws/lambda/python:3.10

# Copy requirements
COPY requirements.txt ${LAMBDA_TASK_ROOT}

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY lambda_function.py ${LAMBDA_TASK_ROOT}
COPY model ${LAMBDA_TASK_ROOT}/model

# Lambda handler
CMD ["lambda_function.lambda_handler"]