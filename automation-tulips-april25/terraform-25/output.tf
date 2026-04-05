output "default_subnet_id" {
  value = data.aws_subnet.default.id
}

output "myvpc" {
  value = data.aws_vpc.default.id
}
