variable "aws_region" {
  description = "AWS region for the project resources"
  type        = string
  default     = "eu-west-2"
}

variable "project_name" {
  description = "Name used to tag and name AWS resources"
  type        = string
  default     = "cloud-devops-fastapi"
}
