import whois


def check_domain(domain):

    try:

        w = whois.whois(domain)

        if w.domain_name:

            return False

        return True

    except:

        return True