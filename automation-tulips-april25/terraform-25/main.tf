
provider "aws" {
  region     = var.aws_region
  access_key = var.access_key
  secret_key = var.secret_key
}

resource "aws_instance" "myinstance" {
  ami           = var.ami_id
  instance_type = var.instance_type
  subnet_id     = data.aws_subnet.default.id
  tags = {
    Name = var.instance_name
  }
}

# default vpc
data "aws_vpc" "default" {
  default = true
}

# list of subnets
data "aws_subnets" "default" {
  filter {
    name   = "vpc-id"
    values = [data.aws_vpc.default.id]
  }
}
data "aws_subnet" "default" {
  id = data.aws_subnets.default.ids[2]
}

