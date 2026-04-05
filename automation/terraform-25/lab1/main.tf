
##############################################
# provider "aws" {
#   region     = "ap-south-1"
#   access_key = "AKIAVMZUIIPBHRVCAMS2"
#   secret_key = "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"
# }

# resource "aws_instance" "my-ec2-instance" {
#   ami           = "ami-0a1235697f4afa8a4"
#   instance_type = "t2.micro"
#   tags = {
#     Name = "web-server"
#   }
# }
################above section deployes ec2 instance without any relative files as we have not used any other separate variable, provider etc files################


provider "aws" {
  region     = var.aws_region
  access_key = var.access_key
  secret_key = var.secret_key_key
}

resource "aws_instance" "Khush_name" {
  ami           = var.ami_id
  instance_type = var.instance_type
  tags = {
    Name = var.instance_name
  }
}