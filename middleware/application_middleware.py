"""
Auto-generated middleware file
Contains middleware functions and groups defined in the collection
"""

import os
from fastapi import Request, HTTPException, status
from starlette.middleware.base import BaseHTTPMiddleware
from typing import Callable, List, Dict, Any
import jwt
from clerk_backend_api import Clerk
from clerk_backend_api.security.types import AuthenticateRequestOptions
import httpx
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware


# Middleware: CORS Middleware
# Slug: cors_middleware
async def cors_middleware_middleware(request: Request) -> Dict[str, Any]:
    """
    CORS Middleware
    Generated from middleware ID: mid_73f47b70536f4222a3bc6a1cb384be47
    """
    try:

        def setup_cors_middleware(app: FastAPI):
            """
            Setup CORS middleware with configuration from environment variables
            """

            # Get CORS configuration from environment variables
            origins = os.getenv("CORS_ORIGIN", "*").split(",")
            methods = os.getenv("CORS_METHOD", "GET,POST,PUT,DELETE,OPTIONS").split(",")
            allowed_headers = os.getenv("CORS_HEADERS", "*").split(",")
            exposed_headers = (
                os.getenv("CORS_EXPOSED_HEADERS", "").split(",")
                if os.getenv("CORS_EXPOSED_HEADERS")
                else []
            )
            credentials = os.getenv("CORS_CREDENTIALS", "false").lower() == "true"
            max_age = int(os.getenv("CORS_MAX_AGE", "3600"))

            # Add CORS middleware
            app.add_middleware(
                CORSMiddleware,
                allow_origins=origins,
                allow_credentials=credentials,
                allow_methods=methods,
                allow_headers=allowed_headers,
                expose_headers=exposed_headers,
                max_age=max_age,
            )

            return app

        return {}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Middleware error: {str(e)}")


# Middleware: IP Filter Middleware
# Slug: ip_filter_middleware
async def ip_filter_middleware_middleware(request: Request) -> Dict[str, Any]:
    """
    IP Filter Middleware
    Generated from middleware ID: mid_f1cd3d7f1ddb42469195efccac02960b
    """
    try:
        from fastapi import FastAPI, Request, Response
        import os
        import socket
        import ipaddress
        from typing import List, Optional, Set

        def setup_ip_filter_middleware(app: FastAPI) -> FastAPI:
            """
            Setup IP Filter middleware with configurable IP whitelisting and blacklisting
            Supports both IP addresses and domain names (which are resolved to IPs)
            """

            # Get configuration from environment variables
            # Allowed IPs/domains (comma-separated list)
            allowed_ips_str = os.getenv("IP_FILTER_ALLOWED_IPS", "")
            allowed_ips_list = (
                [ip.strip() for ip in allowed_ips_str.split(",") if ip.strip()]
                if allowed_ips_str
                else []
            )

            # Disallowed IPs/domains (comma-separated list)
            disallowed_ips_str = os.getenv("IP_FILTER_DISALLOWED_IPS", "")
            disallowed_ips_list = (
                [ip.strip() for ip in disallowed_ips_str.split(",") if ip.strip()]
                if disallowed_ips_str
                else []
            )

            # Whether to enable the filter
            enable_filter = os.getenv("IP_FILTER_ENABLED", "false").lower() == "true"

            # Whether to use whitelist mode (if true, only allowed IPs can access)
            # If false, only disallowed IPs are blocked
            whitelist_mode = (
                os.getenv("IP_FILTER_WHITELIST_MODE", "false").lower() == "true"
            )

            # Cache for resolved domain names to avoid repeated DNS lookups
            domain_to_ip_cache: dict[str, Set[str]] = {}

            def resolve_domain_to_ips(domain: str) -> Set[str]:
                """
                Resolve a domain name to a set of IP addresses
                Returns empty set if resolution fails
                """
                if domain in domain_to_ip_cache:
                    return domain_to_ip_cache[domain]

                try:
                    # Try to resolve domain to IP addresses
                    ip_addresses = set()
                    # Get all IP addresses (IPv4 and IPv6)
                    addr_info = socket.getaddrinfo(domain, None)
                    for addr in addr_info:
                        ip = addr[4][0]
                        ip_addresses.add(ip)
                    domain_to_ip_cache[domain] = ip_addresses
                    return ip_addresses
                except (socket.gaierror, socket.herror, OSError):
                    # Domain resolution failed
                    domain_to_ip_cache[domain] = set()
                    return set()

            def is_valid_ip(ip_str: str) -> bool:
                """Check if a string is a valid IP address"""
                try:
                    ipaddress.ip_address(ip_str)
                    return True
                except ValueError:
                    return False

            def normalize_ip_list(ip_list: List[str]) -> Set[str]:
                """
                Normalize a list of IPs/domains to a set of IP addresses
                Resolves domain names to IP addresses
                """
                normalized_ips = set()

                for item in ip_list:
                    item = item.strip()
                    if not item:
                        continue

                    # If it's already a valid IP, add it directly
                    if is_valid_ip(item):
                        normalized_ips.add(item)
                    else:
                        # Assume it's a domain name and resolve it
                        resolved_ips = resolve_domain_to_ips(item)
                        normalized_ips.update(resolved_ips)

                return normalized_ips

            # Normalize allowed and disallowed lists to sets of IP addresses
            allowed_ips_set = (
                normalize_ip_list(allowed_ips_list) if allowed_ips_list else set()
            )
            disallowed_ips_set = (
                normalize_ip_list(disallowed_ips_list) if disallowed_ips_list else set()
            )

            def get_client_ip(request: Request) -> Optional[str]:
                """
                Extract the client IP address from the request
                Checks X-Forwarded-For, X-Real-IP headers, and direct client host
                """
                # Check X-Forwarded-For header (for requests behind proxies)
                forwarded_for = request.headers.get("X-Forwarded-For")
                if forwarded_for:
                    # X-Forwarded-For can contain multiple IPs, take the first one
                    client_ip = forwarded_for.split(",")[0].strip()
                    if is_valid_ip(client_ip):
                        return client_ip

                # Check X-Real-IP header
                real_ip = request.headers.get("X-Real-IP")
                if real_ip and is_valid_ip(real_ip):
                    return real_ip

                # Fall back to direct client host
                if request.client:
                    client_host = request.client.host
                    if is_valid_ip(client_host):
                        return client_host

                return None

            @app.middleware("http")
            async def ip_filter_middleware(request: Request, call_next):
                # Skip filtering if not enabled
                if not enable_filter:
                    return await call_next(request)

                # Get client IP
                client_ip = get_client_ip(request)

                if not client_ip:
                    # Could not determine client IP, allow by default or block?
                    # For security, you might want to block, but for flexibility, we'll allow
                    # You can change this behavior if needed
                    return await call_next(request)

                # Check if IP is in disallowed list
                if disallowed_ips_set and client_ip in disallowed_ips_set:
                    return Response(
                        content="Access denied: Your IP address is not allowed",
                        status_code=403,
                    )

                # If whitelist mode is enabled, check if IP is in allowed list
                if whitelist_mode:
                    if not allowed_ips_set:
                        # Whitelist mode enabled but no allowed IPs configured
                        # Allow by default (or block if you prefer)
                        return await call_next(request)

                    if client_ip not in allowed_ips_set:
                        return Response(
                            content="Access denied: Your IP address is not in the allowed list",
                            status_code=403,
                        )

                # IP passed all checks, proceed with request
                return await call_next(request)

            return app

        return {}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Middleware error: {str(e)}")


# Middleware Group Dependency Functions


async def default_dependency(request: Request) -> Dict[str, Any]:
    """
    Dependency function for middleware group: default
    Executes all middlewares in the group in sequence
    """
    result = {}

    # Execute cors_middleware
    middleware_result = await cors_middleware_middleware(request)
    if isinstance(middleware_result, dict):
        result.update(middleware_result)
        # Store middleware variables in request.state for API handlers to access
        for key, value in middleware_result.items():
            setattr(request.state, key, value)

    # Execute ip_filter_middleware
    middleware_result = await ip_filter_middleware_middleware(request)
    if isinstance(middleware_result, dict):
        result.update(middleware_result)
        # Store middleware variables in request.state for API handlers to access
        for key, value in middleware_result.items():
            setattr(request.state, key, value)

    return result
