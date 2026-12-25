# Cloud security on AWS

Lab work securing and monitoring workloads on AWS, from the network layer up to managed detection.

## What I did

- **Built an isolated network.** Created a VPC with public and private subnets, route tables, an internet gateway, security groups and network ACLs, so traffic is controlled both at the subnet edge (NACLs) and at the instance (security groups).
- **Stood up a target to test against.** Launched an EC2 instance and deployed DVWA (a deliberately vulnerable web app) behind it, then confirmed an attack worked unprotected: a SQL injection (`1' OR '1'='1`) succeeded against the login.
- **Put managed protection in front of it.** Added an Application Load Balancer, then AWS WAF, and re-ran the same SQL injection — it now returned `403 Forbidden`, blocked at the WAF before reaching the app.
- **Turned on threat detection.** Enabled AWS GuardDuty to watch for malicious and unauthorised activity across the account.

## The point

The same attack, run before and after the controls, shows what each layer actually does: the VPC and security groups decide who can reach the instance, WAF filters the requests that do reach it, and GuardDuty watches for what gets through. I also completed the AWS Academy Cloud Security Foundations course, which framed this around the shared-responsibility model: AWS secures the cloud, the customer secures what they put in it.

## Skills

AWS VPC design, security groups and network ACLs, EC2, Application Load Balancer, AWS WAF, GuardDuty, and testing a control by proving the attack it's meant to stop no longer works.
